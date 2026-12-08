# Revision
# 题型
### Part1:
单选题
### Part2:
Short-Answer Questions.
每个问题: 辨别代码是否能正常变异
如果能编译, 写出输出
如果不能, 修复最多一行错误
如果没有 **确定的输出**, 列出所有可能的输出
### Part3
Java Application
Refer to the provided implementation of a Java application. You may be asked to **draw the GUI
layout**; **complete the empty methods** according to the specications; etc.
读写函数例子:
+ FileReader(String)
+ BufferedReder(Reader)
+ String BufferedReader.readLine()
+ void Reader.close()
+ FileWriter(String)
+ BufferedWriter(Writer)
+ void BufferedWriter.write(String)
+ void Writer.close()

# OOP Basics:
+ OOP principles:
  + Abstraction, encapsulation, inheritance, polymorphism.
+ Is-a relationship:
  + B is-a A if every B can be used anywhere an A is expected.
  + Use when there is true substitutability, not just shared code.
+ Has-a relationship:
  + A has-a B if A contains or references B as part of its state.
  + Use when the relationship is “uses/contains” or when substitutability doesn’t hold.

# Java Basics
+ Files and classes:
  + There is **at most one** public class per file.
  + The file name should **match** the public class.
  + The program’s entry point is the method
    `public static void main(String[] args)`
    defined inside a class.
+ Basic build/run:
  + 通过命令: `javac` 编译 **源代码(source, `.java` )** 到 **字节码(bytecode `.class` ).
    i.e.`javac MyClass.java`
  + JVM在任意平台运行字节码
    `java MyClass`
+ Class and objects
  + class时用于定义state的蓝图
  + object是class的 **运行时实例runtime instance**, 储存在heap上
  + Garbage Collector自动回收object的内存, 如果不再有reference指向它
  + 垃圾管理机制是non-deterministic(我们不知道什么时候发生回收)
  + 没有destructor
    + 析构函数是一种特殊的方法，在对象生命周期结束、被销毁前自动调用
  
# API 文档与 Javadoc

- **为什么需要文档？**  
  良好的注释和 API 文档有助于他人理解代码，是高质量开发的重要部分。

- **Javadoc 是什么？**  
  是从源码中的特殊注释（以 `/**` 开头）自动生成 HTML 格式 API 文档的工具。

- **常用 Javadoc 标签：**
  - `@author`：作者（用于类/接口）
  - `@version`：版本
  - `@param`：方法参数说明
  - `@return`：返回值说明
  - `@exception` 或 `@throws`：抛出的异常
  - `@see`、`@since`、`@deprecated` 等


# Variables
+ Data Types:
  + 8种基本类型 Primitives:
    + 整数: `byte`(8位1字节, $-2^7$ 到 $2^7-1$), `short`(2字节), `int`(4字节), `long`(8字节)
      + `long`使用需在数字后加L或l标识：`long num = 100L;`
    + 浮点: 
      + `float`(单精度32位浮点数，精度约6-7位小数，占用4字节)
      + `double`(双精度64位浮点数，精度约15位小数，占用8字节)
      + 浮点字面量(literal)默认是`double`, 使用f来定义`float`字面量, 如: `3.14f`
    + 字符: `char`
    + 布尔: `boolean`
  + 引用类型:
    + `class`, `interface`, `array`
    + `null`是引用类型的字面量, 不能用作primitives
    + `==`比较的是reference, 而不是这个变量实际的值(用`.equals()`)
    + 引用变量保存着object在heap上的地址
+ 变量作用域 (Scope)
  + 局部变量：定义在方法内部，只在该方法内有效
  + 实例字段：属于每个对象的成员变量，每个对象拥有自己的副本
  + 静态字段：属于类的变量，被该类的所有对象共享
  + 作用域规则：由代码块{}定义，变量只在其声明的代码块内可见
+ 初始化和默认值
  + 局部变量：
    + 必须在使用前明确赋值，否则编译错误
    + 没有默认值
  + 字段(成员变量)和数组元素：自动获得默认值
    + 数值类型(`byte`, `short`, `int`, `long`, `float`, `double`)：默认为`0`或`0.0`
    + `boolean`：默认为`false`
    + `char`：默认为 `'\u0000'`（空字符）
    + 引用类型：默认为null
  + 初始化顺序：
    + 静态字段/静态初始化块：在 **类加载** 时执行一次
    + 实例字段初始化器instance field initializers：在每次创建对象时，**在构造函数主体执行前**运行
+ 类型转换 (Casting)
  + 基本类型转换
    + 拓宽转换 (Widening)：安全且自动(隐式)进行
      + 转换路径：
      + `byte` → `short` → `int` → `long` → `float` → `double`
      + `char` → `int` → `long` → `float` → `double`
      + 例如：`int i = 10;` `double d = i;` (无需显式转换)
    + 窄化转换 (Narrowing)：
      + 需要显式转换，可能丢失精度或改变符号
      + 例如：`double d = 10.5;` `int i = (int)d;` // i=10，小数部分丢失
    + 特殊限制：boolean与任何数值类型之间不能相互转换
  + 引用类型转换
    + 向上转型 (Upcasting)：
      + 子类 → 父类/接口
      + 隐式进行，总是安全的
      + 例如：`Animal a = new Dog(); // Dog是Animal的子类`
    + 向下转型 (Downcasting)：
      + 父类 → 子类
      + 需要显式转换，可能抛出`ClassCastException`
      + 安全做法：先使用`instanceof`检查
        ```java

        Animal a = new Dog();
        if (a instanceof Dog) {
            Dog d = (Dog)a; // 安全的向下转型
        }
  + 在Java中，当 + 运算符的一边是字符串（String），另一边是其他类型时，Java会将非字符串类型自动转换为字符串，然后执行字符串连接
    + 重要规则：
      + 字符串连接优先级：当表达式中有多个 + 运算符时，计算从左到右进行
        `System.out.println("a" + 1 + 2);  // 输出 "a12"（先"a"+1→"a1"，再"a1"+2→"a12"）`
      + 类型转换顺序：一旦遇到字符串连接，后续的 + 运算都会被视为字符串连接
        `System.out.println(1 + 2 + "a");  // 输出 "3a"（先1+2→3，再3+"a"→"3a"）`
+ 包装类 (Wrappers)
  + 基本概念：
    + 每个基本类型都有对应的不可变包装类：
      + `byte` → `Byte`
      + `short` → `Short`
      + `int` → `Integer`
      + `long` → `Long`
      + `float` → `Float`
      + `double` → `Double`
      + `char` → `Character`
      + `boolean` → `Boolean`
    + 特点：
      + 是引用类型，可以为`null`
      + 可用于泛型和集合(如`List<Integer>`，但不能用`List<int>`)
      + 提供了有用的静态方法和常量(如`Integer.MAX_VALUE`)
      + 自动装箱/拆箱
    + 自动装箱：基本类型自动转换为包装类
      + `Integer i = 10; // 相当于 Integer i = Integer.valueOf(10);`
    + 自动拆箱：包装类自动转换为基本类型
      + `int j = i; // 相当于 int j = i.intValue();`
      + 注意：在进行自动拆箱时，若包装类对象为null，会抛出NullPointerException
+ 实际应用提示
  + 优先使用基本类型而非包装类，除非需要null值或用于泛型/集合
  + 避免在循环中频繁进行自动装箱/拆箱，可能影响性能
  + 比较包装类对象时，小范围的整数(-128~127)可能因缓存机制使==成立，但不应依赖此行为
  + 处理引用类型转换时，始终先用`instanceof`验证，避免运行时异常

### Method
+ 基本概念
  + 方法签名：由方法名和有序参数列表共同定义
  + 参数 vs 实参：
    + 形参(Parameters)：方法定义中的占位符
    + 实参(Arguments)：调用方法时传递的实际值
+ Java的参数传递机制
  + Java只支持值传递(pass-by-value)：
  + 基本类型：传递值的副本，方法内修改不会影响原始值
  + 引用类型：传递引用的副本，具有特殊行为：
    ```java
    void modifyObject(Person p) {
        p.setName("New Name"); // 影响原始对象（修改对象状态）
        p = new Person();      // 不影响调用者的引用（只改变局部引用）
    }
  + 关键点：可以修改对象内容，但不能改变原始引用指向
+ 方法重载 (Overloading)
  + 定义与规则
    + 定义：同一类中具有相同名称但不同参数列表的方法
    + 决议时机：在编译时确定调用哪个重载版本
    + 区分依据：方法名 + 参数类型 + 参数顺序
    + 不区分因素：
      + 返回类型（不能仅靠返回类型重载）
      + 抛出的异常类型
      + 参数名称
        ```Java
        public class Calculator {
            public int add(int a, int b) { return a + b; }
            public double add(double a, double b) { return a + b; } // 有效重载
            public int add(int x, int y) { return x + y; } // 编译错误！与第一个方法签名相同
        }
+ 构造函数重载
  + 构造函数遵循与普通方法相同的重载规则
  + 允许通过不同参数初始化对象
    ```Java
    public class Person {
        public Person() { /* 默认构造函数 */ }
        public Person(String name) { /* 带参构造函数 */ }
        public Person(String name, int age) { /* 带两个参数的构造函数 */ }
    }
+ 方法重写 (Overriding)
  + 定义与特性
    + 定义：子类提供与父类相同签名方法的新实现
    + 决议时机：在运行时通过动态分派确定调用哪个实现
    + 关键原则：实现"IS-A"关系的多态行为
    + 重写规则
      + 协变返回类型：子类方法可以返回父类方法返回类型的子类型
        ```Java
        class AnimalFactory {
            Animal create() { return new Animal(); }
        }

        class DogFactory extends AnimalFactory {
            @Override
            Dog create() { return new Dog(); } // 有效：Dog是Animal的子类
        }
    + 访问修饰符：
      + 不能降低可见性（如父类public，子类不能为private/protected/default
        + 可以提高可见性（如父类protected，子类可以为public）
    + 异常处理：
      + 不能添加新的或更广泛的受检异常(checked exceptions)
      + 可以减少抛出的异常或使用更窄的异常
      + 不受限制的非受检异常(unchecked exceptions)
    + 最佳实践：始终使用@Override注解
      + 让编译器验证签名是否匹配
      + 防止因拼写错误导致意外重载而非重写
### 构造函数详解
+ 基本特性
  + 命名规则：与类名相同
  + 无返回类型：甚至没有void
  + 不被继承：子类不能继承父类的构造函数
  + 默认构造函数：
    + 仅当类中没有定义任何构造函数时，编译器才会生成无参构造函数
    + 生成的构造函数调用super()并具有与类相同的访问级别
  + this关键字的使用
    + 解决字段遮蔽：当参数名与字段名相同时
      ```Java
      public class Person {
          private String name;
          
          public Person(String name) {
              this.name = name; // this.name指实例字段，name指参数
          }
      }
+ 构造函数链式调用
  + 规则与机制
    + 第一条语句限制:
      + 构造函数的第一条语句必须是：
        + `this(...)`：调用同一类中的另一个构造函数
        + `super(...)`：调用直接父类的构造函数
        + 如果省略，编译器自动插入super()
    + 链式调用示例：
        ```Java
        public class Person {
            private String name;
            private int age;
            
            // 主构造函数
            public Person(String name, int age) {
                this.name = name;
                this.age = age;
            }
            
            // 委托给主构造函数
            public Person(String name) {
                this(name, 0); // 调用另一个构造函数
            }
            
            // 调用父类构造函数
            public Employee(String name, int age, String company) {
                super(name, age); // 调用父类Person的构造函数
                this.company = company;
            }
        }
  + 父类构造函数调用
    + 关键规则：如果父类没有无参构造函数，子类必须显式调用父类的某个构造函数
        ```Java
        class Parent {
            Parent(String name) { /* 没有无参构造函数 */ }
        }

        class Child extends Parent {
            Child() {
                super("default"); // 必须显式调用，否则编译错误
            }
        }

### Modifier
+ 访问修饰符 (Access Modifiers)
    |修饰符|访问范围|说明|
    |------|-----|-----|
    |`public`	|任何地方|无限制访问|
    |`protected`|同包 + 子类|同包内任意类，以及不同包的子类可访问|
    |package-private (i.e. 无修饰符)|同包内|只有同一包内的类可访问|
    |`private`|仅本类|只能在声明它的类内部访问|

  + 关于`private`成员的重要特性
    + `private`方法：
      + 不会被继承
      + 不能被重写(override)
    + `private`字段：
      + 不会被继承
      + 只能在声明它的类内直接访问
+ `static` 修饰符
  + 核心概念
    + 将成员绑定到类而非实例
    + 静态初始化块(`static { ... }`)在类初始化时只运行一次
    + 访问方式：`ClassName.member`
    + 静态成员可以被隐藏(hiding)，而非重写(overriding)；选择的成员 **取决于引用类型**
        ```Java
        class Parent{
            public static void f(){
                System.out.println("Parent's method");
            }
        }
        class Children extends Parent{
            public static void f(){
                System.out.println("Children's method");
            }
        }

        Parent ref = new Children();
        ref.f();                    //"Parent's method"
        ((Children) ref).f();       //"Children's method"
  + 静态字段特性
    + 静态字段不会被序列化（默认序列化机制）
    + 局部变量不能是`static`（编译错误）
    + 通常用于常量、共享资源、计数器等
  + 静态方法特性
    + 典型用途：工具方法、工厂方法
    + 不能使用 `this`/`super`
    + 不能直接访问非静态实例成员
    + 常见模式：单例模式中的`getInstance()`、工具类如`Math.max()`
  + 静态内部类
    ```Java
    public class OuterClass {
        private static int staticField = 1;
        private int instanceField = 2;
        
        public static class StaticNestedClass {
            public void display() {
                System.out.println(staticField); // 可以访问外部类的静态成员
                // System.out.println(instanceField); // 编译错误！不能访问实例成员
            }
        }
    }
    + 没有对外部类实例的隐式引用（节省内存）
    + 只能访问外部类的静态成员
    + 创建方式：new OuterClass.StaticNestedClass()
+ `final` 修饰符
  + 核心概念
    + 防止进一步修改
    + 适用于变量、方法、类
  + `final`变量
    + 引用类型：引用不能改变指向，但对象内部状态可以改变
        ```Java
        final List<String> list = new ArrayList<>();
        list.add("item"); // 允许！修改对象内容
        list = new ArrayList<>(); // 编译错误！不能重新赋值引用
        ```
    + 基本类型：值不能改变
    + 空白`final`字段：必须在构造函数结束前初始化
        ```Java
        public class Example {
            private final int value; // 空白final字段
            
            public Example(int v) {
                this.value = v; // 必须在构造函数中初始化
            }
        }
  + `final`方法与类
    + `final`方法：
      + 不能被子类重写
      + 仍然可以被重载
    + `final`类：
      + 不能被继承
      + 所有方法隐式为`final`
      + 典型例子：`String`、`Integer`等包装类
+ `abstract` 修饰符
  + 核心概念
    + 定义不完整类型，强制子类提供具体实现
  + 抽象类规则
    + 如果类包含任何抽象方法，则类必须声明为abstract
    + 抽象类可以包含：
      + 字段
      + 构造函数
      + 具体方法
      + 抽象方法
    + 不能被实例化：`new AbstractClass()` 会导致编译错误
    + 不能同时为abstract和final（矛盾）
  + 抽象方法限制
    + 不能同时为以下修饰符：
      + `private`（子类无法访问实现）
      + `static`（属于类而非实例）
      + `final`（不能被重写）
      + `synchronized`（无实际意义，因为没有实现）
+ 其他重要修饰符
+ `synchronized`
  + 目的：提供线程安全，确保共享可变状态的一致性
  + 实例方法：锁在this对象上
    `public synchronized void update() { /* 同步在this上 */ }`
  + 静态方法：锁在Class对象上
    `public static synchronized void updateStatic() { /* 同步在Class对象上 */ }`
+ `transient`
  + 目的：标记字段在默认序列化中被排除
  + 常见用途：
    + 临时计算值
    + 安全敏感数据
    + 无法序列化的资源（如数据库连接）
        ```Java
        public class User implements Serializable {
            private String username;
            private transient String password; // 不会被序列化
        }
+ Java类加载与初始化的完整顺序

| 阶段 | 执行顺序 | 说明 |
|------|----------|------|
| **1. 类加载** | 1.1 加载Object类<br>1.2 加载父类<br>1.3 加载子类 | 类加载是递归过程，从根类开始 |
| **2. 静态初始化** | 2.1 父类静态变量<br>2.2 父类静态块<br>2.3 子类静态变量<br>2.4 子类静态块 | 按代码出现顺序执行<br>静态初始化只发生一次 |
| **3. main执行** | 3.1 开始执行main方法 | 程序入口点 |
| **4. 实例初始化**(如果有) | 4.1 父类实例变量<br>4.2 父类实例块<br>4.3 父类构造函数<br>4.4 子类实例变量<br>4.5 子类实例块<br>4.6 子类构造函数 | 每次创建新对象时执行<br>构造链从父类到子类 |

## 关键规则

1. **类加载顺序**：总是从父类到子类，递归到Object
   - JVM必须先加载父类，才能加载子类
   - 这确保继承结构的完整性

2. **静态成员初始化**：
   - 静态变量和静态块按照在类中**出现的代码顺序**执行
     - 在Java中，静态成员（包括静态变量和静态代码块）严格按照它们在类中出现的代码顺序进行初始化，与类型无关。
   - 父类的静态成员**总是先于**子类的静态成员初始化
   - 静态初始化只在类首次被主动使用时发生一次

3. **main方法执行**：
   - 所有相关类的静态初始化完成后，才执行main方法
   - main方法是静态的，不依赖任何实例

4. **实例初始化**（如果main中创建对象）：
   - 先初始化父类实例成员，再初始化子类实例成员
   - 构造函数调用链从父类到子类
   - 实例初始化每次创建新对象时都会发生

记住：**静态初始化在类加载时发生，实例初始化在对象创建时发生，main方法执行在所有静态初始化完成后开始**。这是Java类生命周期的核心规则。

### Inheritance
+ Object
  + 任何类最终都 `extends Object` 
    + `Object`具有方法:
      + `equal`: 比较逻辑上是否相等(`==` 比较引用地址)
      + `hashCode`: 返回哈希值，必须与equals()保持一致
      + `toString`: 返回对象的human-readable字符串表示
      + `getClass`: 返回运行时类对象
+ inheritance 继承
  + Java只能单继承, 每个class只能`extends`一个类
  + 字段被隐藏(hiding)而非重写(overriding)
  + 字段访问在编译时通过引用类型决定
  + `this`引用当前实例，`super`引用父类成员
  + 可通过`super.method()`和`super.field`访问被覆盖/隐藏的父类非`private`成员
+ Interface
  + 接口定义类型契约 contract，不能被实例化
  + 接口字段都是`public static final`常量
  + 接口方法默认是`public abstract`
  + `interface`可以`extends`其他`interface`
    + Java 8+新增：
      + `default`方法：提供默认实现
      + `static`方法：类级别的工具方法
    + Java 9+新增：
      + `private`方法：辅助default/static方法实现
+ 类与接口关系
  + 类可以实现多个接口：`class A implements B, C, D`
  + 抽象类可以实现接口但不提供具体实现
  + 具体类必须实现所有接口方法，除非继承自已实现这些方法的父类

### String (java.lang.String)
+ 核心特性
  + 不可变性(Immutability): String是不可变的字符序列，一旦创建后内容无法更改
    ```Java
    String s = "Hello";
    s.concat(" World"); // 返回新字符串，s本身不变
    System.out.println(s); // 仍输出"Hello"
  + 创建方式
    + 字面量创建:
      + `String s1 = "Hello"; // 存储在字符串常量池中`
    + 构造函数创建:
      + `String s2 = new String("Hello"); // 在堆上创建新对象`
  + 连接操作:
    ```Java
    String s3 = "Hello" + " World"; // 编译器优化
    String s4 = "Hello".concat(" World"); // 明确方法调用
  + 重要方法
    + ![alt text](image.png)
  + 性能考虑
    + 频繁修改字符串时，使用`StringBuilder`或`StringBuffer`更高效
    + 字符串常量池优化：字面量创建的相同字符串会共享同一对象

### Array (int[], String[], 等)
+ 核心特性
  + 固定大小: 创建后大小不能改变
  + 单一类型: 只能存储同一种类型的元素
  + 零基索引: 第一个元素索引为0
  + 连续内存: 元素在内存中连续存储
+ 创建方式
  + 使用new关键字:
    ```Java
    int[] numbers = new int[5]; // [0, 0, 0, 0, 0]
    String[] names = new String[3]; // [null, null, null]
  + 初始化器:
    ```Java
    int[] values = {1, 2, 3, 4, 5};
    String[] fruits = {"Apple", "Banana", "Cherry"};
+ 关键特点
  + 唯一属性: 只有length字段（不是方法）
    ```Java
    int size = numbers.length; // 正确
    // int size = numbers.size(); // 错误，数组没有size()方法
  + 无内置方法: 数组对象本身没有方法
  + 多维数组: Java支持不规则(ragged)数组
    ```Java
    int[][] matrix = new int[3][]; // 创建3行
    matrix[0] = new int[2]; // 第一行2列
    matrix[1] = new int[4]; // 第二行4列
    matrix[2] = new int[3]; // 第三行3列
+ 局限性
  + 无法动态调整大小
  + 不支持直接添加/删除元素
  + 没有内置的contains(), indexOf()等实用方法
  + 需要手动实现这些功能或使用Arrays工具类:
    ```Java
    import java.util.Arrays;
    boolean found = Arrays.asList(fruits).contains("Apple");
### ArrayList (java.util.ArrayList)
+ 核心特性
  + 动态大小: 根据需要自动扩展容量
  + 泛型支持: 使用类型参数<E>确保类型安全
  + 对象容器: 不能直接存储基本类型，需使用包装类
    `ArrayList<Integer> numbers = new ArrayList<>(); // 而非ArrayList<int>`
+ 创建与初始化
    ```Java
    // 创建空ArrayList
    ArrayList<String> list = new ArrayList<>();

    // 创建并初始化
    ArrayList<String> names = new ArrayList<>(Arrays.asList("Alice", "Bob", "Charlie"));
+ 重要方法
    ![alt text](image-1.png)
+ 内部实现
  + 基于动态数组实现
  + 默认初始容量为10
  + 当空间不足时，自动扩容(通常增加50%)
  + 随机访问时间复杂度O(1)，插入/删除时间复杂度O(n)

# 序列化 (Serialization)

### 基本概念
- **定义**：
  + 序列化是将对象图转换为字节流的过程，用于存储或传输；
  + 反序列化则是将字节流重构为对象
- **特点**：整个可达对象图（所有关联对象）都会被序列化
- **应用场景**：对象持久化、网络传输、缓存等

### 实现方式
- **Serializable接口**：
  - 标记接口（没有方法）
  - 用于标识一个类可以被序列化
  - 示例：`public class MyClass implements Serializable {...}`

- **serialVersionUID**：
  - 私有静态final long类型的字段
  - 作用：作为类的序列化版本标识符
  - 重要性：确保序列化和反序列化时类版本兼容
  - 声明方式：
    ```java
    private static final long serialVersionUID = 1L;
    ```
  
  序列化步骤:
    ```Java
      // 序列化（保存对象）
    try (FileOutputStream fs = new FileOutputStream("MyGame.sav");
        ObjectOutputStream os = new ObjectOutputStream(fs)) {
        os.writeObject(character1);
        os.writeObject(character2);
    }

    // 反序列化（恢复对象）
    try (FileInputStream fs = new FileInputStream("MyGame.sav");
        ObjectInputStream is = new ObjectInputStream(fs)) {
        GameCharacter c1 = (GameCharacter) is.readObject();
        GameCharacter c2 = (GameCharacter) is.readObject();
    }
    ```
+ 关键概念
  + 流类型：
    + 连接流(Connection stream)：直接连接数据源/目的地（如FileOutputStream）
    + 链式流(Chain stream)：增强功能，必须连接到其他流（如ObjectOutputStream）
+ Serializable接口：
  + 标记接口（无方法需要实现）
  + 类必须实现此接口才能被序列化
  + 若超类可序列化，子类自动可序列化
+ `transient`关键字：
  + 标记不应被序列化的变量
  + 反序列化时获得默认值（null、0等）
+ 序列化特性
  + 保存整个对象图（包括所有引用的对象）
  + 智能识别重复对象，避免重复存储
  + 反序列化时：
    + 不调用对象构造函数
    + 只有非序列化超类的构造函数会被调用
    + `transient`变量获得默认值
+ 版本控制
  + serialVersionUID：用于验证类版本兼容性
  + 自动生成或手动指定：
  + `private static final long serialVersionUID = 6385147890911367760L;`
+ 安全变更（通常可保持兼容）：
  + 添加新实例变量
  + 添加/移除继承类
  + 改变变量访问级别
+ 危险变更（通常导致不兼容）：
  + 删除实例变量
  + 改变变量类型
  + 将非`transient`变量改为`transient`
  + 改变类在继承层次中的位置

# 套接字编程 (Sockets)
## 客户端-服务器模型
+ 基本工作原理
  + 客户端连接到服务器
  + 服务器建立连接并添加客户端到参与者列表
  + 客户端通过服务器与其他客户端通信
  + 服务器将消息分发给所有参与者（包括发送者）
+ 关键概念
  + 在Java中，网络通信本质上是I/O操作，只是连接流不同
  + java.net包处理所有底层网络细节
  + 客户端必须知道服务器的IP地址和TCP端口号
+ Socket连接
  + 什么是Socket
  + java.net.Socket类表示两个应用程序之间的连接
  + 可能在不同物理机器上运行
  + 创建Socket连接示例：
  ```Java
  Socket socket = new Socket("192.168.1.103", 5000);
  // IP地址           端口号
  ```
+ TCP端口
  + 16位无符号数字，分配给特定服务器应用
  + 允许不同客户端连接到同一机器但与不同应用通信
  + 端口0-1023为保留端口（HTTP:80, Telnet:23, FTP:20, SMTP:25, POP3:110等）
  + 自定义服务器端口号应为1024-65535
+ 重要：单个端口只能有一个程序，否则会抛出java.net.BindException
  + 从Socket读取数据
  + 四个简单步骤
    1. 创建到服务器的Socket连接
   `Socket sock = new Socket("127.0.0.1", 5000); // 127.0.0.1为本机地址`
    2. 创建InputStreamReader
   `nputStreamReader streamReader = new InputStreamReader(sock.getInputStream());`
    3. 创建BufferedReader
   `BufferedReader reader = new BufferedReader(streamReader);`
    4. 读取数据
   `String line = reader.readLine();`
+ 数据流链
  + 服务器数据 → Socket输入流(字节) → InputStreamReader(转为字符) → BufferedReader(缓冲字符) → 客户端
+ 向Socket写入数据
  + 三个简单步骤
    1. 创建到服务器的Socket连接.   
    `Socket sock = new Socket("127.0.0.1", 5000);`
    2. 创建PrintWriter          
    `PrintWriter writer = new PrintWriter(sock.getOutputStream());`
    3. 写入数据      
    ```Java
    writer.println("message to send"); // 添加换行符
    writer.print("another message");   // 不添加换行符
    ```
+ 数据流链
  ```Text
  客户端 → PrintWriter(字符) → Socket输出流(字节) → 服务器
  ```
+ 服务器Socket
  + 工作原理
    + 服务器应用在特定端口创建ServerSocket
    `ServerSocket serverSock = new ServerSocket(5000);`
    + 服务器等待新客户端连接
    `Socket sock = serverSock.accept(); // 此方法会阻塞`
    + 客户端建立Socket连接
    `Socket sock = new Socket("192.168.1.103", 5000);`
    + 服务器创建新Socket与该客户端通信
    `Socket clientSock = serverSock.accept(); // 返回与客户端通信的Socket`
+ 关键点
  + accept()方法会阻塞，等待客户端连接
  + 当客户端连接时，返回一个普通Socket，包含客户端的IP和端口号
  + 基本服务器示例（每日建议服务器）使用无限循环处理客户端请求

### 基本组件
- **ServerSocket类**：
  - 表示服务器端监听器
  - 绑定到本地特定端口
  - 等待并接受客户端连接
  - 关键方法：
    ```java
    ServerSocket serverSocket = new ServerSocket(port); // 创建并绑定端口
    Socket clientSocket = serverSocket.accept(); // 阻塞等待客户端连接
    ```

- **Socket类**：
  - 表示两个应用程序之间连接的端点
  - 封装了输入/输出流
  - 用于客户端和服务器之间的通信
  - 基本用法：
    ```java
    // 客户端
    Socket socket = new Socket(host, port);
    // 服务器端（由accept()返回）
    Socket clientSocket = serverSocket.accept();
    ```

### 通信流程
1. 服务器创建ServerSocket并绑定到特定端口
2. 服务器调用accept()方法阻塞等待客户端连接
3. 客户端创建Socket连接到服务器
4. 服务器accept()返回，建立连接
5. 双方通过Socket的输入/输出流进行通信
6. 通信结束后关闭连接
    ```Java
    // 客户端代码
    Socket socket = null;
    BufferedReader reader = null; 
    BufferedWriter writer = null;

    try {
        // 1. 创建连接
        socket = new Socket("localhost", 12345);
        
        // 2. 正确创建输入/输出流（修正点）
        reader = new BufferedReader(new InputStreamReader(socket.getInputStream(), "UTF-8"));
        writer = new BufferedWriter(new OutputStreamWriter(socket.getOutputStream(), "UTF-8"));
        
        // 3. 通信
        writer.write("Hello Server!");
        writer.newLine();
        writer.flush(); // 必须flush才能发送数据
        
        String response = reader.readLine();
        System.out.println("服务器响应: " + response);
        
    } catch (IOException e) {
        e.printStackTrace();
    } finally {
        // 4. 资源清理（关键！）
        try {
            if (writer != null) writer.close();
            if (reader != null) reader.close();
            if (socket != null) socket.close();
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
    ```
    ```Java
    // 服务器代码
    ServerSocket serverSocket = null;
    Socket socket = null;
    BufferedReader reader = null;
    BufferedWriter writer = null;

    try {
        // 1. 创建ServerSocket并绑定端口
        serverSocket = new ServerSocket(12345);
        System.out.println("服务器已启动，等待客户端连接...");
        
        // 2. accept()阻塞等待连接
        socket = serverSocket.accept();
        System.out.println("客户端已连接: " + socket.getInetAddress());
        
        // 3. 正确创建输入/输出流
        reader = new BufferedReader(new InputStreamReader(socket.getInputStream(), "UTF-8"));
        writer = new BufferedWriter(new OutputStreamWriter(socket.getOutputStream(), "UTF-8"));
        
        // 4. 通信
        String request = reader.readLine();
        System.out.println("收到客户端消息: " + request);
        
        writer.write("已收到: " + request);
        writer.newLine();
        writer.flush(); // 确保数据发送
        
    } catch (IOException e) {
        e.printStackTrace();
    } finally {
        // 5. 资源清理（关键！）
        try {
            if (writer != null) writer.close();
            if (reader != null) reader.close();
            if (socket != null) socket.close();
            if (serverSocket != null) serverSocket.close();
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
    ```

# 多线程编程
+ 为什么需要多线程
  + 基本服务器一次只能处理一个客户端
  + 无法在完成当前客户端请求前接受新请求
  + 解决方案：为每个新客户端Socket分配一个新线程
  + 同样，客户端需要单独线程同时发送和接收消息
+ 什么是线程
  + 线程是执行路径，有自己调用栈存储方法调用和局部变量
  + 每个应用至少有一个线程（主线程）
  + 主线程可创建额外线程（工作线程）并行处理不同任务
  + 多线程使应用更响应，将长时间运行任务移至工作线程
+ Java中创建线程的步骤
![alt text](image-3.png)
+ `Runnable`接口
  + 定义单一方法：`void run()`
  + 通过构造函数将`Runnable`对象传给`Thread`，告诉线程要执行的任务
  + 调用`start()`时，新线程开始执行，`Runnable`的`run()`方法被压入新线程栈顶
+ 线程状态
  + 线程生命周期
    + NEW：创建Thread对象但尚未启动
    + RUNNABLE：调用start()后，等待JVM调度器选择执行
    + RUNNING：被JVM调度器选择执行，调用栈激活
    + BLOCKED：线程休眠、等待另一线程完成、等待流数据等时
  + 线程调度
    + 调度器决定：
      + 哪个线程从RUNNABLE转为RUNNING
      + 何时线程离开RUNNING状态
      + 线程离开RUNNING后去向
    + 无API可控制调度器
      + 重要：不要依赖调度器特定行为设计程序
    + 使线程休眠
      + 让线程定期休眠有助于轮流执行
        ```Java
        try {
            Thread.sleep(2000); // 休眠2000毫秒
        } catch (Exception ex) {
            ex.printStackTrace();
        }```
      + 休眠线程会离开RUNNING状态，让其他线程运行
      + 线程不会在指定时间前唤醒
      + 唤醒后总是回到RUNNABLE状态
+ 并发问题
  + 问题根源
    + 当两个或更多线程访问堆上同一对象时可能发生
    + 多线程几乎同时访问同一对象导致竞争条件，可能造成数据损坏
  + 经典案例：银行账户
    + 史密斯夫妇共享银行账户, 他们总是在取款前检查余额，确保账户不透支
    + 问题在于：检查余额和取款之间会睡着
    + 醒来后不检查余额直接取款
+ 代码问题
```Java
public void makeWithdrawal(int amount) {
    if (account.getBalance() >= amount) {
        System.out.println(getName() + " is about to withdraw");
        Thread.sleep(500); // 睡觉
        System.out.println(getName() + " wakes up");
        account.withdraw(amount); // 不检查直接取款
        // 可能导致透支
    }
}
```
+ 同步
  + 解决方案
  + 确保线程检查账户余额后，能保证在其他线程检查前完成取款
  + 使`makeWithdrawal()`方法原子化（不可分割）
  + 使用`synchronized`关键字修饰方法
    ```Java
    private synchronized void makeWithdrawal(int amount) {
        // ...
    }```
  + 原则：保护数据时，同步操作该数据的方法
+ 对象锁
  + 每个Java对象有一把锁和唯一钥匙
  + 大多数时候锁是解锁状态
  + 对象锁仅在有同步方法时起作用
  + 线程只有获得对象钥匙才能进入同步方法
  + 重要：即使对象有多个同步方法，仍然只有一把钥匙
  + 一旦线程进入对象的同步方法，其他线程不能进入该对象的任何同步方法
+ 死锁问题
  + 什么是死锁
  + 两个线程各自持有对方需要的钥匙
  + 典型场景：
    + 线程A进入对象foo的同步方法，获得foo钥匙
    + 线程A休眠，仍持有foo钥匙
    + 线程B进入对象bar的同步方法，获得bar钥匙
    + 线程B尝试进入foo的同步方法，但无法获得钥匙（A持有），进入等待
    + 线程A醒来，尝试进入bar的同步方法，但无法获得钥匙（B持有），进入等待
    + 两个线程永远等待
+ 重要注意事项
  + Java没有死锁处理机制，甚至不会检测死锁发生
  + 完全依靠开发者谨慎设计避免死锁
  + 设计多线程应用时必须考虑锁的获取顺序

### Runnable接口
- **定义**：表示一个可执行任务的接口
- **特点**：
  - 仅包含一个无参无返回值的方法：`void run()`
  - 代表要在线程中执行的代码
- **使用方式**：
  ```java
  class MyTask implements Runnable {
      public void run() {
          // 任务代码
      }
  }
  
  // 创建并启动线程
  Thread thread = new Thread(new MyTask());
  thread.start();
  ```

### Thread类
- **定义**：表示执行的物理线程，管理线程的生命周期
- **关键方法**：
  - `start()`：启动新线程，JVM调用run()方法
  - `run()`：包含线程执行的代码
  - `join()`：等待线程终止
  - `sleep(long millis)`：使当前线程休眠指定毫秒数
  - `interrupt()`：中断线程

### 两种线程创建方式
1. **实现Runnable接口**（推荐）：
   ```java
   Runnable task = () -> {
       // 任务代码
   };
   Thread thread = new Thread(task);
   thread.start();
   ```

2. **继承Thread类**：
   ```java
   class MyThread extends Thread [ ](c) 
   ```


# Java GUI编程 - Swing技术笔记

## 1. Swing概述
- **定义**：Swing (javax.swing.*) 是Java的主要GUI工具包
- **特点**：轻量级组件（不依赖本地对等体）
- **常用组件**：
  - 顶层容器：`JFrame`, `JDialog`
  - 面板：`JPanel`
  - 控件：`JButton`, `JLabel`, `JTextField`, `JTextArea`
  - 选择组件：`JCheckBox`, `JList`
  - 菜单：`JMenuBar`
  - 对话框：`JOptionPane`
  - 辅助组件：`JScrollPane`

## 2. JFrame基础  
创建和配置基本窗口:
```java
JFrame frame = new JFrame("窗口标题");
frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE); // 设置关闭操作
frame.setSize(400, 300); // 设置窗口大小
frame.setVisible(true); // 显示窗口
```
- **重要方法**：
  - `setDefaultCloseOperation()`：设置窗口关闭行为
  - `setSize(width, height)`：设置窗口尺寸
  - `setVisible(boolean)`：控制窗口可见性
  - `add(component, region)`：添加组件（使用BorderLayout时）

## 3. 布局管理器
布局管理器控制组件的放置和调整大小，无需手动指定坐标。

### BorderLayout（JFrame默认布局）
- **区域划分**: `North`, `South`, `East`, `West`, `Center`
- **特点**：每个区域最多一个组件
- **示例**：
  ```java
  frame.setLayout(new BorderLayout());
  frame.add(new JButton("North"), BorderLayout.NORTH);
  ```
  

### FlowLayout（JPanel默认布局）
- **特点**：从左到右放置组件，空间不足时自动换行
- **示例**：
  ```java
  panel.setLayout(new FlowLayout());
  panel.add(new JButton("按钮1"));
  panel.add(new JButton("按钮2"));
  ```
  

### BoxLayout
- **特点**：在单一水平或垂直线上排列组件
- **示例**：
  `panel.setLayout(new BoxLayout(panel, BoxLayout.Y_AXIS)); // 垂直排列`
  

### GridBagLayout
- **特点**：基于约束条件在灵活网格中放置组件
- **适用场景**：复杂布局需求

## 4. 事件处理 - ActionListener
+ 处理按钮点击等GUI动作：
  ```java
  JButton btn = new JButton("转换为大写");

  // 创建监听器
  class CapitalizeListener implements ActionListener {
      public void actionPerformed(ActionEvent e) {
          // 按钮点击时执行的代码
      }
  }

  // 注册监听器
  btn.addActionListener(new CapitalizeListener());
  ```

- **触发时机**：按钮点击、菜单选择、在文本字段中按Enter键
- **注册方法**：`component.addActionListener(listener)`

## 5. 常用Swing组件详解

### JList（单选模式）
```java
// 创建列表
String[] items = {"选项1", "选项2", "选项3"};
JList<String> list = new JList<>(items);

// 设置单选模式
list.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);

// 放入滚动面板
JScrollPane scrollPane = new JScrollPane(list);

// 获取选中值
String selected = list.getSelectedValue();
```

### JTextArea与JScrollPane
```java
// 创建多行文本区域（10行，30列）
JTextArea area = new JTextArea(10, 30);

// 设置自动换行
area.setLineWrap(true);
area.setWrapStyleWord(true);

// 设置为只读
area.setEditable(false);

// 添加滚动功能
JScrollPane scrollPane = new JScrollPane(area);
```

### JOptionPane确认对话框
```java
int result = JOptionPane.showConfirmDialog(
    frame,
    "是否要将文本转换为大写?",
    "确认",
    JOptionPane.OK_CANCEL_OPTION
);

// 处理结果
if (result == JOptionPane.OK_OPTION) {
    // 用户点击了OK
} else if (result == JOptionPane.CANCEL_OPTION) {
    // 用户点击了取消
}
```

## 6. 完整GUI工作流程示例
1. **初始设置**：创建JFrame窗口，添加JTextArea（在中心区域）和JButton（如"转换为大写"）
2. **用户交互**：用户在JTextArea中输入文本
3. **事件触发**：用户点击"转换为大写"按钮
4. **确认操作**：显示JOptionPane确认对话框，询问用户是否继续
5. **处理响应**：
   - 用户点击"确定"：将文本转换为大写
   - 用户点击"取消"：不做任何操作
6. **更新界面**：将转换后的文本显示回JTextArea

## 7. 典型GUI开发流程
1. 创建JFrame并设置默认关闭操作
2. 选择合适的布局管理器
3. 创建并添加组件到容器
4. 为交互组件注册事件监听器
5. 调用`setVisible(true)`显示界面

> **提示**：良好的GUI设计应遵循用户界面设计原则，确保界面直观、响应迅速且易于使用。

# 文本文件 I/O
```Java
// 高效写入文本
try (FileWriter fw = new FileWriter("data.txt");
     BufferedWriter bw = new BufferedWriter(fw)) {
    bw.write("Hello World");
    bw.newLine();
    bw.flush(); // 确保数据写入
}

// 高效读取文本
try (FileReader fr = new FileReader("data.txt");
     BufferedReader br = new BufferedReader(fr)) {
    String line;
    while ((line = br.readLine()) != null) {
        System.out.println(line);
    }
}
```
+ 最佳实践
  + 始终处理I/O异常
  + 使用`try-with-resources`自动关闭资源
  + 为缓冲流指定合适的缓冲区大小
  + 指定字符编码（如UTF-8）避免乱码
  + 频繁I/O操作使用缓冲流提高性能
  + 序列化敏感数据时考虑安全性
  + 重要数据使用手动指定的`serialVersionUID`
+ 注意事项
  + I/O操作耗时，避免在UI线程执行
  + 文件不存在时，`FileOutputStream`会创建新文件
  + `FileInputStream`要求文件必须存在
  + 序列化不能保存静态变量
  + 对象必须完全可序列化，否则整个操作失败


# Java异常处理

## 什么是异常

### 风险行为
- 当调用非自己编写的类方法时，该方法可能执行危险操作
- 例如：打开不存在的文件、连接不可用的服务器
- 需要知道方法是否具有风险，以便处理可能出现的异常情况
- 示例：
  ```java
  public class Cow {
      void moo() {
          if (serverDown()) {
              explode();  // 潜在风险操作
          }
      }
  }
  ```

### Java中的异常
- 当运行时发生故障，方法可以抛出异常
- 异常是`Exception`类（或其子类）的对象
- 风险方法需要：
  - 使用`throws`关键字声明可能抛出的异常类型
  - 使用`throw`关键字抛出异常对象
  ```java
  public void takeRisk() throws BadException {
      if (abandonAllHope()) {
          throw new BadException();
      }
  }
  ```

## 异常类层次结构
```Text
Throwable
├── getMessage()
├── printStackTrace()
│
├── Exception
│   ├── IOException
│   ├── InterruptedException
│   └── RuntimeException
│       ├── ClassCastException
│       └── NullPointerException
│
└── Error (通常不应捕获)
```


## 处理异常

### Try/Catch块
- 调用风险方法时使用try/catch块
- 向编译器表明：
  - 知道可能发生的异常情况
  - 已准备好处理它
- 示例：
  ```java
  public void crossFinger() {
      try {
          anObject.takeRisk();
      } catch (Exception ex) {
          System.out.println("Aaargh!");
          ex.printStackTrace();  // 打印堆栈跟踪
      }
  }
  ```
- 编译器不关心如何处理异常，只关心是否处理了它

### Try/Catch块中的控制流程

#### 情况1：风险方法成功
- try块完成执行
- catch块永远不会运行
- 方法继续执行catch块下面的代码
  ```java
  try {
      x.doRiskyThing();
      System.out.println("We did it!");  // 会执行
  } catch (Exception ex) {
      System.out.println("Bummer...");   // 不会执行
  }
  System.out.println("Out of the risky zone");  // 会执行
  ```

#### 情况2：风险方法抛出异常
- try块的其余部分不会执行
- catch块执行
- 方法继续执行catch块下面的代码
  ```java
  try {
      x.doRiskyThing();  // 抛出异常
      System.out.println("We did it!");  // 不会执行
  } catch (Exception ex) {
      System.out.println("Bummer...");   // 会执行
  }
  System.out.println("Out of the risky zone");  // 会执行
  ```

### Finally块
- 放置必须执行的代码，无论是否发生异常
- 当try或catch块完成时，finally块运行
- finally块完成后，方法继续执行剩余代码
  ```java
  try {
      turnOnOven();
      x.bake();  // bake() throws BakingException
  } catch (BakingException ex) {
      ex.printStackTrace();
  } finally {
      turnOffOven();  // 总是执行
  }
  ```

#### 关键特性
- **即使try或catch块中有return语句，finally块仍会运行**
- 执行流程：跳转到finally块，然后返回到return语句
  ```java
  try {
      turnOnOven();
      x.bake();
  } catch (BakingException ex) {
      ex.printStackTrace();
      return;  // finally块在return之前运行
  } finally {
      turnOffOven();
  }
  ```

## 异常类型

### 非检查型异常 (Unchecked Exceptions)
- `RuntimeException`及其子类
- **不被编译器检查**
- 通常源于代码逻辑问题，而非无法预测的运行时条件
  - 例如：将引用转换为不兼容类型、访问空指针
- 编译器不检查：
  - 方法是否声明抛出`RuntimeException`
  - 调用者是否承认可能在运行时获得该异常（使用try/catch）
- **重要原则**：try/catch块用于处理异常情况，而非修复代码缺陷

### 检查型异常 (Checked Exceptions)
- 所有非`RuntimeException`子类的异常
- **被编译器检查**
- 抛出检查型异常的方法必须使用`throws`声明
- 调用可能抛出检查型异常的方法时，必须：
  - 使用try/catch块处理异常
  - 或使用`throws`声明"规避"异常（ducking）

## 规避异常 (Ducking Exceptions)

### 基本概念
- 不想处理异常时，可以通过声明来规避
  ```java
  public void foo() throws ClothingException {
      laundry.doLaundry();  // doLaundry() throws ClothingException
  }
  ```
- 当方法抛出异常时：
  - 该方法立即从调用栈弹出
  - 异常被抛给栈中的下一个方法（调用者）
- 如果调用者也是规避者，它也会被弹出，异常继续向上传递
- 重复此过程，直到调用链中的某个方法处理该异常

### 调用栈示例
1. **初始状态**：main()调用foo()，foo()调用doLaundry()
   ```
   doLaundry()  <- 正在运行，抛出ClothingException
   foo()
   main()
   ```

2. **doLaundry()弹出**：异常传递给foo()，但foo()是规避者
   ```
   foo()        <- 异常传递到这里，但foo()不处理
   main()
   ```

3. **foo()弹出**：异常传递给main()，但main()也是规避者
   ```
   main()       <- 异常传递到这里，但main()不处理
   ```

4. **main()弹出**：异常传递给JVM，JVM关闭程序
   ```
   JVM          <- 异常最终传递到这里，程序终止
   ```

## 异常处理规则

### 有效结构
- **不能**只有catch或finally块而没有try块
  ```java
  void go() {
      Foo f = new Foo();
      f.foof();
      catch (FooException ex) { }  // 编译错误！
  }
  ```
  
- **不能**在try块和catch块之间放置代码
  ```java
  try {
      x.doStuff();
  }
  int y = 43;  // 编译错误！
  catch (Exception ex) { }
  ```
  
- try块**必须**后跟catch块、finally块或两者
  ```java
  try {
      x.doStuff();
  } finally {
      // 清理代码
  }
  ```
  
- 仅有finally块的try块仍必须声明异常
  ```java
  void go() throws FooException {
      try {
          x.doStuff();
      } finally {
          // 清理代码
      }
  }
  ```

## 处理多个异常

### 声明多个异常
- 方法可以抛出多个异常，必须声明所有检查型异常
  ```java
  public void doLaundry() throws PantsException, ShirtException {
      // 可能抛出任意一种异常的代码
  }
  ```
- 编译器确保处理了所有被调用方法抛出的检查型异常

### 捕获多个异常
- 在try块下堆叠多个catch块
  ```java
  try {
      laundry.doLaundry();
  } catch (PantsException pex) {
      // 处理PantsException
  } catch (ShirtException lex) {
      // 处理ShirtException
  }
  ```

### 异常匹配规则
- JVM从第一个catch块开始检查，直到找到匹配的catch块
  ```java
  try {
      anObject.riskyMethod();
  } catch (Exception1 ex1) { // 首先检查
  } catch (Exception2 ex2) { // 其次检查
  } catch (Exception3 ex3) { // 依此类推
  } catch (Exception4 ex4) {
  }
  ```

### 多态异常处理
- 如果多个异常有共同超类，方法可以只声明超类
  ```
  ClothingException
      ├── PantsException
      └── ShirtException
          ├── TeeShirtException
          └── DressShirtException
  ```
  ```java
  public void doLaundry() throws ClothingException {
      // 可能抛出ClothingException的任何子类
  }
  ```

- catch块可以捕获特定异常及其所有子类
  ```java
  try {
      laundry.doLaundry();
  } catch (ClothingException ex) {
      // 处理所有ClothingException子类
  }
  ```

### Catch块排序规则
- 多个catch块必须按**从具体到通用**的顺序排列
  ```java
  try {
      laundry.doLaundry();
  } catch (TeeShirtException tex) {  // 最具体
      // 处理TeeShirtException
  } catch (ShirtException pex) {     // 较通用
      // 处理ShirtException及其未被前面捕获的子类
  } catch (ClothingException ex) {   // 最通用
      // 处理所有其他ClothingException
  }
  ```
- **违反此规则会导致编译错误**：如果通用异常排在具体异常前面，具体异常的catch块将永远无法到达

## 最佳实践

1. **合理使用异常**
   - 仅用于异常情况，而非正常控制流程
   - 不要使用异常处理代码逻辑错误

2. **精确捕获异常**
   - 捕获最具体的异常类型
   - 避免过度使用`catch (Exception e)`，除非确实需要处理所有异常

3. **资源管理**
   - 使用finally块确保资源正确释放
   - 考虑使用Java 7+的try-with-resources语句自动管理资源

4. **异常信息**
   - 提供有意义的异常消息
   - 适当使用`printStackTrace()`进行调试，但生产代码中应记录异常

5. **设计原则**
   - 检查型异常：用于可恢复的预期问题
   - 非检查型异常：用于编程错误或不可恢复的情况
   - 考虑自定义异常类以提高代码可读性和可维护性