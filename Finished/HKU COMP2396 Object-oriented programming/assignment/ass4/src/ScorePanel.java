import javax.swing.*;
import java.awt.*;

/**
 * A panel that displays and updates the win/loss/draw statistics for the Tic-Tac-Toe game.
 */
public class ScorePanel extends JPanel {

    private JLabel title;
    private JLabel PW;
    private JLabel CW;
    private JLabel D;
    private JLabel PWN;
    private JLabel CWN;
    private JLabel DN;

    private int PWNumber = 0;
    private int CWNumber = 0;
    private int DNumber = 0;

    private Font textFont;

    /**
     * Increments the player win number by one and updates the corresponding display label.
     */
    public void playerWins() {
        PWNumber++;
        PWN.setText(Integer.toString(PWNumber));
    }

    /**
     * Increments the computer win number by one and updates the corresponding display label.
     */
    public void computerWins() {
        CWNumber++;
        CWN.setText(Integer.toString(CWNumber));
    }

    /**
     * Increments the draw number by one and updates the corresponding display label.
     */
    public void draws() {
        DNumber++;
        DN.setText(Integer.toString(DNumber));
    }

    /**
     * Constructs a new {@code ScorePanel} with initial scores set to zero.
     */
    public ScorePanel() {
        setLayout(new GridLayout(4, 2));

        textFont = new Font("Arial", Font.PLAIN, 17);

        title = new JLabel("Score");
        PW = new JLabel("Player Wins : ");
        CW = new JLabel("Computer Wins : ");
        D = new JLabel("Draws : ");
        PWN = new JLabel("0");
        CWN = new JLabel("0");
        DN = new JLabel("0");

        // Apply consistent font
        title.setFont(textFont);
        PW.setFont(textFont);
        CW.setFont(textFont);
        D.setFont(textFont);
        PWN.setFont(textFont);
        CWN.setFont(textFont);
        DN.setFont(textFont);

        add(title);
        add(new JLabel());
        add(PW);
        add(PWN);
        add(CW);
        add(CWN);
        add(D);
        add(DN);
    }
}