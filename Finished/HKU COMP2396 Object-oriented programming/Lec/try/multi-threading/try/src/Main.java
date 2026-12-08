public class Main {
    public static void main(String[] args) {
        Thread t1 = new Thread(() -> {for(int i=0;i<2;i++)System.out.println(1);});
        Thread t2 = new Thread(() -> {for(int i=0;i<2;i++)System.out.println(2);});
        Thread t3 = new Thread(() -> {for(int i=0;i<2;i++)System.out.println(3);});

        t1.start();t2.start();t3.start();
        return;
    }
}