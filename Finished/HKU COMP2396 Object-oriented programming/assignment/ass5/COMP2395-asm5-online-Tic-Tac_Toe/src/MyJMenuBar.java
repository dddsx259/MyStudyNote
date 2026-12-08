import javax.swing.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class MyJMenuBar extends JMenuBar {


    public MyJMenuBar(JFrame frame) {
        JMenu controlMenu = new JMenu("Control");
        JMenuItem exitMenuItem = new JMenuItem("Exit");
        exitMenuItem.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                frame.dispose();
            }
        });
        controlMenu.add(exitMenuItem);
        add(controlMenu);

        JMenu helpMenu = new JMenu("Help");
        JMenuItem instructionMenuItem = new JMenuItem("Instructions");
        instructionMenuItem.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                MyDialog.instructions(frame);
            }
        });
        helpMenu.add(instructionMenuItem);
        add(helpMenu);
    }
}
