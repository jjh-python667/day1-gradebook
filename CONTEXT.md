# CONTEXT

## 项目目标
- Python 练习项目：实现零依赖的内存成绩单 `Gradebook` 及配套单元测试。

## 目录树（精简）
<!-- TREE:START -->
```
.
├── .github/workflows/test.yml
├── .gitignore
├── CONTEXT.md
├── README.md
├── gradebook.py
└── test_gradebook.py
```
<!-- TREE:END -->

## 核心接口 / 模块
- `gradebook.py`：`Gradebook` 类（添加学生、录入校验成绩、查询个人/班级平均分与学生列表）
- `test_gradebook.py`：`unittest` 单元测试套件

## 当前卡点
- 无

## 最近改动
- 修复损坏的 `test_gradebook.py` 语法并补充完整单元测试，完善 `gradebook.py` 类型注解与输入校验，补充 `.gitignore`、`README.md` 与 CI。
