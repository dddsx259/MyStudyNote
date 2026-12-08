import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.time.format.DateTimeFormatter;

/**
 * A panel located at the bottom of the main game window that allows the player to input their name
 * and displays a continuously updating current time label.
 * <p>
 * Once a valid name is submitted, the name field and submit button are effectively disabled
 * (via internal flag) to prevent re-submission.
 * </p>
 */
public class BottomPanel extends JPanel {
    private final JTextField nameField;
    private boolean isSubmitName;
    private final JLabel currentTimeLabel;

    /**
     * Constructs a new {@code BottomPanel} associated with the given main frame.
     * <p>
     * Initializes UI components for name input and real-time clock display.
     * A Swing {@link Timer} updates the time label every 500 milliseconds.
     * </p>
     *
     * @param frame the parent {@link MyFrame} instance used to notify when the player name is submitted.
     *              Must not be null.
     */
    public BottomPanel(MyFrame frame) {
        setLayout(new BorderLayout());

        isSubmitName = false;
        JLabel messageLabel = new JLabel("Enter your name: ");
        messageLabel.setFont(new Font("Arial", Font.PLAIN, 20));
        nameField = new JTextField();
        JButton submitButton = new JButton("Submit");
        submitButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                String name = nameField.getText();
                if (!isSubmitName && !name.isEmpty()) {
                    isSubmitName = true;
                    frame.setPlayerName(name);
                }
            }
        });

        currentTimeLabel = new JLabel("Current Time: " + java.time.LocalTime.now().format(DateTimeFormatter.ofPattern("HH:mm:ss")));
        currentTimeLabel.setFont(new Font("Arial", Font.BOLD, 20));
        int timerDelay = 500;
        new Timer(timerDelay, new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                currentTimeLabel.setText("Current Time: " + java.time.LocalTime.now().format(DateTimeFormatter.ofPattern("HH:mm:ss")));
            }
        }).start();
        JPanel currentTimePanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        currentTimePanel.add(currentTimeLabel);

        add(messageLabel, BorderLayout.WEST);
        add(nameField, BorderLayout.CENTER);
        add(submitButton, BorderLayout.EAST);
        add(currentTimePanel, BorderLayout.SOUTH);
    }
}