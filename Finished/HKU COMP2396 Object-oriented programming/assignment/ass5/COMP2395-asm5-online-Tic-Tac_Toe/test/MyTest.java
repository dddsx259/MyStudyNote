import javax.swing.*;

public class MyTest {
    private static JFrame createtestJFrame(){
        JFrame frame = new JFrame();
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setSize(800, 800);
        return frame;
    }

    public static void testMyJMenuBar(){
        JFrame frame = createtestJFrame();
        JMenuBar menuBar = new MyJMenuBar(frame);
        frame.setJMenuBar(menuBar);
        frame.setVisible(true);
    }

    public static void testMyDialog(){
        JFrame frame = createtestJFrame();
        frame.setVisible(true);
        MyDialog.instructions(frame);
    }

    public static void main(String[] args) {
        //testMyJMenuBar();
        testMyDialog();
        return;
    }
}
