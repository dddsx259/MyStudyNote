import javax.swing.*;
import java.awt.*;

public class ScorePanel extends JPanel {
    private final JLabel PWN;
    private final JLabel CWN;
    private final JLabel DN;
    private int P1WNumber;
    private int P2WNumber;
    private int DNumber;

    public void player1Wins(){
        P1WNumber += 1;
        PWN.setText(Integer.toString(P1WNumber));
    }

    public void player2Wins(){
        P2WNumber += 1;
        CWN.setText(Integer.toString(P2WNumber));
    }

    public void draws(){
        DNumber += 1;
        DN.setText(Integer.toString(DNumber));
    }

    public ScorePanel() {
        setLayout(new GridLayout(4, 2));

        JLabel title = new JLabel("Score");
        JLabel PW = new JLabel("Player 1 Wins : ");
        JLabel CW = new JLabel("Player 2 Wins : ");
        JLabel d = new JLabel("Draws : ");
        PWN =  new JLabel("0");
        CWN = new JLabel("0");
        DN = new JLabel("0");
        Font textFont = new Font("Arial", Font.PLAIN, 17);
        title.setFont(textFont);
        PW.setFont(textFont);
        CW.setFont(textFont);
        d.setFont(textFont);
        PWN.setFont(textFont);
        CWN.setFont(textFont);
        DN.setFont(textFont);
        P1WNumber = 0;
        P2WNumber = 0;
        DNumber = 0;

        add(title);
        add(new JLabel());
        add(PW);
        add(PWN);
        add(CW);
        add(CWN);
        add(d);
        add(DN);

        setVisible(true);
    }
}
