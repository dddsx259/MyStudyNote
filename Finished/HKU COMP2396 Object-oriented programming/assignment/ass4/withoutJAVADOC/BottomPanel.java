import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.time.format.DateTimeFormatter;

public class BottomPanel extends JPanel {
    private JLabel messageLabel;
    private JTextField nameField;
    private JButton submitButton;
    private boolean isSubmitName;
    private JLabel currentTimeLabel;
    private JPanel currentTimePanel;
    private int timerDelay;

    public BottomPanel(MyFrame frame) {
        setLayout(new BorderLayout());

        isSubmitName = false;
        messageLabel = new JLabel("Enter your name: ");
        messageLabel.setFont(new Font("Arial", Font.PLAIN, 20));
        nameField = new JTextField();
        submitButton = new JButton("Submit");
        submitButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                String name = nameField.getText();
                if(!isSubmitName && !name.equals("")){
                    isSubmitName = true;
                    frame.setPlayerName(name);
                }
            }
        }
        );

        currentTimeLabel = new JLabel("Current Time: " + java.time.LocalTime.now().format(DateTimeFormatter.ofPattern("HH:mm:ss")));
        currentTimeLabel.setFont(new Font("Arial", Font.BOLD, 20));
        timerDelay = 500;
        new Timer(timerDelay, new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                currentTimeLabel.setText("Current Time: " + java.time.LocalTime.now().format(DateTimeFormatter.ofPattern("HH:mm:ss")));
            }
        }).start();
        currentTimePanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        currentTimePanel.add(currentTimeLabel);

        add(messageLabel, BorderLayout.WEST);
        add(nameField, BorderLayout.CENTER);
        add(submitButton, BorderLayout.EAST);
        add(currentTimePanel, BorderLayout.SOUTH);
    }
}
