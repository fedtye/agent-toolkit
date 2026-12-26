import java.util.List;
import java.util.Objects;

public final class Order {
    record OrderId(long value) {
        OrderId {
            if (value <= 0) throw new IllegalArgumentException("订单号必须为正数");
        }
    }

    sealed interface Result permits Accepted, Rejected {}
    record Accepted(OrderId id, List<String> items) implements Result {
        Accepted {
            Objects.requireNonNull(id);
            items = List.copyOf(items);
            if (items.isEmpty()) throw new IllegalArgumentException("订单至少包含一件商品");
        }
    }
    enum Rejected implements Result { INVALID_ID, NO_ITEMS }

    static Result place(String rawId, List<String> items) {
        final OrderId id;
        try {
            id = new OrderId(Long.parseLong(rawId));
        } catch (IllegalArgumentException ex) {
            return Rejected.INVALID_ID;
        }
        if (items == null || items.isEmpty()) return Rejected.NO_ITEMS;
        return new Accepted(id, items);
    }

    public static void main(String[] args) {
        var items = new java.util.ArrayList<>(List.of("键盘"));
        var result = place("42", items);
        items.clear();
        if (!result.equals(new Accepted(new OrderId(42), List.of("键盘")))
                || place("0", items) != Rejected.INVALID_ID
                || place("x", items) != Rejected.INVALID_ID
                || place("42", items) != Rejected.NO_ITEMS) {
            throw new AssertionError("订单契约验证失败");
        }
        System.out.println("订单边界与防御性复制验证通过");
    }
}
