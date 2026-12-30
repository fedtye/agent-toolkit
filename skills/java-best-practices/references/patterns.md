# Java 实践

## 先确定项目约束

从 Maven 的 compiler.release、父 POM、Gradle toolchain、包装脚本和 CI 确认编译目标。运行环境的 JDK 可能更高。Java 8 或 11 项目使用不可变类、枚举和工厂方法。Java 17 可以使用 record 和 sealed interface。Java 21 可用正式的模式匹配 switch。不要默认打开预览特性。

## 把错误挡在入口

- 同为 long 的订单号和客户号用不同值类型，避免交换实参仍能编译。只在值类型构造时检查固有约束，依赖数据库的唯一性由数据库保证。
- 成功与拒绝各自携带必要数据。无附加信息的状态用枚举，分支数据不同时再引入独立类型。枚举 switch 表达式列出所有分支，避免用兜底掩盖新增成员。
- 协议已有 OpenAPI 或 Protobuf 定义时沿用生成类型，适配层映射到领域类型。处理 JSON 时使用项目现有绑定器和校验器，区分缺失、空值、格式错和越权。未知对象先检查 instanceof，避免原始集合和未经校验的泛型转换。
- 普通 List 能表达空集合时保留它。只有非空是业务承诺时才在构造处约束。record 只固定字段引用，List.copyOf 可防御外部结构变更，元素自身仍可能可变。
- 参数有业务联系且容易传错时，用命名参数对象。查询无结果可返回 Optional，批量查询约定空集合，基础设施异常单独传播。不要把数据库不可用当作查无记录。

[订单示例](Order.java) 约定商品编码已经过入口校验。从本目录运行以下命令。

```sh
java --source 17 Order.java
```

尝试把 List.copyOf(items) 换成直接使用传入列表。原列表清空后订单内容也会变化，示例中的断言应失败。

## 逐项示例

以下示例按 [Java 开发规范](../SKILL.md) 的规则展开。原则见 [类型约束](../../principle-type-system-discipline/SKILL.md) 和 [系统边界](../../principle-boundary-discipline/SKILL.md)。片段相互独立，沿用工程已有类型和依赖。

### 语义类型

在边界解析 UUID，把验证过的值交给下游。同样是 UUID 的用户标识和智能体标识不会被误传。沿用项目已有的值类型约定。

```java
record AgentId(UUID value) {
    AgentId { Objects.requireNonNull(value); }

    static AgentId parse(String raw) {
        var uuid = UUID.fromString(raw);
        if (!uuid.toString().equalsIgnoreCase(raw)) {
            throw new IllegalArgumentException("智能体标识格式错误");
        }
        return new AgentId(uuid);
    }
}

void focusAgent(AgentId id) { /* 此处直接使用已验证的标识 */ }
```

### 可辨识的变体

`loading` 加可空的 `diff`、`error` 允许同时加载、成功和失败。用具体子类型作为唯一判别依据，保持同一套命名和判别方式。

```java
sealed interface DiffState permits Loading, Ready, Failed {}
record Loading() implements DiffState {}
record Ready(GitDiff diff) implements DiffState {
    Ready { Objects.requireNonNull(diff); }
}
record Failed(String error) implements DiffState {
    Failed { Objects.requireNonNull(error); }
}
```

### 构造式建模

如果每个抽奖调用方都要先检查列表长度，改为从普通列表进入领域时收窄一次。类型本身就包含首项。

```java
record NonEmpty<T>(T head, List<T> tail) {
    NonEmpty {
        Objects.requireNonNull(head);
        tail = List.copyOf(tail);
    }

    static <T> Optional<NonEmpty<T>> from(List<T> xs) {
        if (xs.isEmpty()) return Optional.empty();
        return Optional.of(new NonEmpty<>(xs.get(0), xs.subList(1, xs.size())));
    }
}

String pickWinner(NonEmpty<String> entries, Random random) {
    int i = random.nextInt(entries.tail().size() + 1);
    return i == 0 ? entries.head() : entries.tail().get(i - 1);
}
```

偶数项用 `List<Pair<T>>` 表达，需要平铺时再展开。时间范围别靠注释约定起点小于等于终点。以起点与非负时长构造，按需推导终点。

```java
record Pair<T>(T left, T right) {}

record TimeRange(Instant start, Duration duration) {
    TimeRange {
        if (duration.isNegative()) throw new IllegalArgumentException("时长不能为负");
        start.plus(duration); // 同时确认终点没有超出 Instant 范围
    }
    Instant end() { return start.plus(duration); }
}
```

已有 `Duration` 能区分普通数字和时长，不必再套一层。若工程约定毫秒数且不会和其他数值混用，也可用经过非负校验的 `long`。

### 最简单的完备类型

空列表求和有自然答案，保留列表。直接对可能为空的会话列表调用 `get(0)` 会隐藏前提。对已经按时间倒序排列的输入，可加强参数，也可允许结果缺失。

```java
int sum(List<Integer> xs) { return xs.stream().mapToInt(Integer::intValue).sum(); }
Session newestSession(NonEmpty<Session> xs) { return xs.head(); }
Optional<Session> newestSession(List<Session> xs) { return xs.stream().findFirst(); }
```

### 未知输入

RPC、JSON 解析结果、消息、进程间通信、文件、环境变量和数据库结果都属于外部输入。直接把嵌套字段强转成字符串没有保障。

```java
Optional<String> readBar(Object input) {
    if (input instanceof Map<?, ?> root && root.get("foo") instanceof Map<?, ?> foo
            && foo.get("bar") instanceof String bar) {
        return Optional.of(bar);
    }
    return Optional.empty();
}
```

### 优先使用现有模式

先找已有的运行时模式库和定义，让一份模式负责校验并生成类型。不要再维护一套会与模式偏离的手写接口和判断函数。例如工程用 Protobuf 定义用户时，由模式生成消息类与角色枚举，再映射到领域类型。

```java
enum Role { ADMIN, MEMBER }
record User(UUID id, Role role) {
    User { Objects.requireNonNull(id); Objects.requireNonNull(role); }
}

User parseUser(byte[] data) throws InvalidProtocolBufferException {
    UserMessage message = UserMessage.parseFrom(data);
    return new User(UUID.fromString(message.getId()), switch (message.getRole()) {
        case ADMIN -> Role.ADMIN;
        case MEMBER -> Role.MEMBER;
        case UNSPECIFIED, UNRECOGNIZED -> throw new IllegalArgumentException("未知角色");
    });
}
```

失败是预期分支时，用项目已有的解析结果类型明确表示成功或错误。换用别的模式库时沿用它已有的生成或绑定机制，不为一次校验新增依赖。

### 去掉不安全的强转

`(User) data` 可能崩溃，检查映射里有 `id` 也无法证明用户名存在。若先定义领域类型，把解析器返回值绑定到这个具体类型，编译器就能拒绝缺少参数的构造调用。

```java
record NamedUser(String id, String name) {
    NamedUser { Objects.requireNonNull(id); Objects.requireNonNull(name); }
}

NamedUser parseNamedUser(Object data) {
    if (data instanceof Map<?, ?> m && m.get("id") instanceof String id
            && m.get("name") instanceof String name) {
        return new NamedUser(id, name);
    }
    throw new IllegalArgumentException("用户缺少字符串标识或姓名");
}
```

移除强转前，查明编译器为什么无法推断。

- 缺判别依据时引入密封变体。
- 来源类型过宽，如 `Map<String, ?>`，先收窄。
- 边界未定型时交给定义该结构的模式解析。仅在不存在模式时新建。
- 无法直接表达时，用语义类型或受编译器约束的构造器。

### 收窄次序与类型判断

1. 优先用密封类型的模式匹配或枚举分支，编译器可以检查覆盖范围。
2. 对松散对象检查必要键是否存在。Java 的 `containsKey` 只能证明键存在，还要检查值类型。
3. 对对象使用 `instanceof` 模式，基本类型通过对应的装箱类型检查。
4. 上面做不到时才自定义判断。命名要与验证内容一致，普通布尔函数不能让 Java 自动收窄实参。
5. 只有验证后才能强转。

```java
sealed interface Shape permits Circle, Rect {}
record Circle(double radius) implements Shape {}
record Rect(double width, double height) implements Shape {}

boolean isCircle(Shape s) { return s instanceof Circle; }

double area17(Shape s) {
    if (s instanceof Circle c) return Math.PI * c.radius() * c.radius();
    if (s instanceof Rect r) return r.width() * r.height();
    throw new IllegalArgumentException("不支持的形状");
}
```

### 穷举变体

Java 21 的密封类型模式匹配支持穷举。返回值场景直接返回表达式，执行动作时使用穷举的模式语句。省去 `default`，增加子类型后编译器会要求补齐分支。

```java
double area(Shape s) {
    return switch (s) {
        case Circle c -> Math.PI * c.radius() * c.radius();
        case Rect r -> r.width() * r.height();
    };
}

void handle(Shape s) {
    switch (s) {
        case Circle c -> drawCircle(c);
        case Rect r -> drawRect(r);
    }
}
```

### 编译期契约

不要把宽泛的配置对象强转成目标类型。用构造器校验形状，用枚举保留有限取值，用 `var` 保留推断出的具体类型。Java 没有字符串字面量类型。

```java
enum Theme { DARK, LIGHT }
record Config(Theme theme, int cols) {}
var config = new Config(Theme.DARK, 3);
```

### 边界校验

- Protobuf、JSON-RPC 等线上格式需要向前兼容时，用解析器支持的忽略未知字段选项，例如 Protobuf JSON 的 `JsonFormat.parser().ignoringUnknownFields()`。必填字段和业务约束仍需检查。
- 持久化 JSON 携带版本号，解析处捕获预期异常，明确迁移或拒绝路径。
- 不在调用链深处重复校验。

### 从模式派生类型

已有 `.proto`、OpenAPI、GraphQL 或数据库迁移定义时，优先使用生成类型。复制一份包含检查总数、名称和状态的摘要类型会随模式演化而漂移。用现有访问器选择需要的数据，或让生成器提供投影。

```java
void renderChecks(ChecksMessage message) {
    renderTotal(message.getTotalCount());
    for (var check : message.getChecksList()) {
        renderCheck(check.getName(), check.getStatus());
    }
}
```

新写接口前查看已有投影、参数、返回类型、异步结果泛型和局部推断结果。

### 参数对象

`openFile(uri, 10, 1, 10, 1)` 中交换两个整数仍能编译。Java 的记录构造器也有顺序，结合具名构建器或语义类型消除歧义。

```java
var selection = Selection.builder()
        .startLineNumber(10).startColumn(1)
        .endLineNumber(10).endColumn(1).build();
openFile(OpenFileRequest.builder().uri(uri).selection(selection).build());
```

逐帧渲染、分词、解析或其他紧凑循环中，如果分配成本确实重要，就跳过这种包装。

## 副作用与并发

- 对外操作先明确原子边界。数据库事务回滚无法撤销已发出的 HTTP 请求。检查代理自调用、事务传播、异常回滚条件和异步线程上下文。涉及 Spring 时通过容器实际调用验证。
- 只对已知临时错误做有上限的重试。用业务键、唯一约束和持久化结果处理重复请求。并发测试用屏障控制交错，核对最终数据和副作用次数。
- 用 try-with-resources 管理本方法拥有的资源。等待设置超时，捕获 InterruptedException 后优先向上传播，不能传播时恢复中断并结束任务。明确线程池由谁关闭。
- 保留异常链，使用项目日志框架记录请求标识、阶段与结果。避免记录令牌、原始请求体和个人信息。金额使用最小货币单位或明确舍入规则的 BigDecimal，时间逻辑注入 Clock。

## 按工程选择验证方式

以下以 OrderTest 为例，替换成真实测试类和模块路径，优先使用项目包装脚本。

```sh
./mvnw -Dtest=OrderTest test
./mvnw verify
./gradlew test --tests '*OrderTest'
./gradlew check
```

先确认实际发现并执行了目标测试。使用 JUnit 参数化测试覆盖非法边界，用真实持久化测试验证唯一约束和事务回滚。只替换本地无法控制的外部依赖。性能疑问按 [性能核验](../../benchmark-checklist/SKILL.md) 处理。
