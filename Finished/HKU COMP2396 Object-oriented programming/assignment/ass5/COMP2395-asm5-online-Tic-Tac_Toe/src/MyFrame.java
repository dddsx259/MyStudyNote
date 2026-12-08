import java.awt.*;
import javax.swing.*;

public class MyFrame extends JFrame {
    public static final int X = 1;
    public static final int O = 2;
    private JPanel scorePanel;
    private JPanel messagePanlel;
    private JLabel messageTitle;
    private JPanel bottomPanel; // Input name and show current time;
    private String playerName;
    private JPanel chessBoard;
    private Player player;
    private int frameHeight;
    private int frameWidth;

    private JMenuBar createMyJMenuBar(){
        return  new MyJMenuBar(this);
    }

    private void setFrame(){
        setTitle("Tic Tac Toe");
        setSize(frameWidth, frameHeight);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLayout(new BorderLayout());
        add(messagePanlel, BorderLayout.NORTH);
        add(chessBoard, BorderLayout.CENTER);
        add(scorePanel, BorderLayout.EAST);
        add(bottomPanel, BorderLayout.SOUTH);
        setJMenuBar(createMyJMenuBar());
        setVisible(true);
    }

    public void setPlayerName(String name){
        playerName = name;
        setTitle("Tic Tac Toe-Player" + player.playerNumber + ": " + playerName);
        messageTitle.setText("Welcome " + playerName);
        player.playerHaveSetName();
    }

    public JPanel getChessBoard(){
        return chessBoard;
    }

    public MyFrame(Player player) {
        frameHeight = 800;
        frameWidth = 800;
        this.player = player;

        scorePanel = new ScorePanel();
        messageTitle = new JLabel("Enter your player name…");
        messageTitle.setFont(new Font("Arial", Font.BOLD, 20));
        messagePanlel =  new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanlel.add(messageTitle);
        messagePanlel.setVisible(true);
        chessBoard = new ChessBoard(this, scorePanel, player);
        bottomPanel = new BottomPanel(this);
        setFrame();
    }
}
