# 创建笔记

运行 `./mvnw -Dit.test=CreateNoteIT verify`。向 POST /notes 提交唯一标题，核对 201、生成的编号和数据库记录。再提交空标题，核对 400 且没有新增记录。按本次测试编号清理。
