import javax.swing.*;
import java.awt.*;

public class ScorePanel extends JPanel {
    private JLabel title;
    private JLabel PW;
    private JLabel CW;
    private JLabel D;
    private JLabel PWN;
    private JLabel CWN;
    private JLabel DN;
    private int PWNumber;
    private int CWNumber;
    private int DNumber;
    private Font textFont;

    public void playerWins(){
        PWNumber += 1;
        PWN.setText(Integer.toString(PWNumber));
    }

    public void computerWins(){
        CWNumber += 1;
        CWN.setText(Integer.toString(CWNumber));
    }

    public void draws(){
        DNumber += 1;
        DN.setText(Integer.toString(DNumber));
    }

    public ScorePanel() {
        setLayout(new GridLayout(4, 2));

        title = new JLabel("Score");
        PW = new JLabel("Player Wins : ");
        CW = new JLabel("Computer Wins : ");
        D = new JLabel("Draws : ");
        PWN =  new JLabel("0");
        CWN = new JLabel("0");
        DN = new JLabel("0");
        textFont = new Font("Arial", Font.PLAIN, 17);
        title.setFont(textFont);
        PW.setFont(textFont);
        CW.setFont(textFont);
        D.setFont(textFont);
        PWN.setFont(textFont);
        CWN.setFont(textFont);
        DN.setFont(textFont);
        PWNumber = 0;
        CWNumber = 0;
        DNumber = 0;

        add(title);
        add(new JLabel());
        add(PW);
        add(PWN);
        add(CW);
        add(CWN);
        add(D);
        add(DN);

        setVisible(true);
    }
}
