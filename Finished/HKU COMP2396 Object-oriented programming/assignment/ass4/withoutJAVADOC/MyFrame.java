import java.awt.*;
import java.awt.event.*;
import javax.swing.*;

public class MyFrame extends JFrame {
    public static final int PLAYER = Block.X;
    public static final int COMPUTER = Block.O;
    public int nowPlayer;
    private JPanel scorePanel;
    private JPanel messagePanlel;
    private JLabel messageTitle;
    private JPanel bottomPanel; // Input name and show current time;
    private String playerName;
    private JPanel chessBoard;
    private int frameHeight;
    private int frameWidth;

    private void instructions(){
        JLabel infoLabel = new JLabel(
                "<html>" +
                "Some information about the game:<br>" +
                "- The move is not occupied by any mark<br>" +
                "- The move is made in the player's turn.<br>" +
                "- The move is made within the 3 x 3 board.<br><br>" +
                "The game would continue and switch among the player and the computer until it reaches either one of the following conditions:<br>" +
                "&nbsp;&nbsp;&nbsp;- Player wins.<br>" +
                "&nbsp;&nbsp;&nbsp;- Computer wins.<br>" +
                "&nbsp;&nbsp;&nbsp;- Draw." +
                "</html>"
        );
        JButton yesButton = new JButton("Yes");

        JDialog instructionsDialog = new JDialog(this, "Instructions", true);
        instructionsDialog.setDefaultCloseOperation(JDialog.DISPOSE_ON_CLOSE);
        instructionsDialog.setResizable(true);
        instructionsDialog.setAlwaysOnTop(true);
        instructionsDialog.setLocationRelativeTo(null);
        instructionsDialog.setLayout(new BorderLayout());
        instructionsDialog.add(infoLabel, BorderLayout.NORTH);
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        buttonPanel.add(yesButton);
        instructionsDialog.add(buttonPanel, BorderLayout.SOUTH);
        yesButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                instructionsDialog.dispose();
            }
        });
        yesButton.setSize(60,20);
        instructionsDialog.pack();

        instructionsDialog.setVisible(true);
    }

    private JMenuBar createMenuBar(){
        JMenuBar menuBar = new JMenuBar();
        JMenu controlMenu = new JMenu("Control");
        JMenuItem exitMenuItem = new JMenuItem("Exit");
        exitMenuItem.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                dispose();
                System.exit(0);
            }
        });
        controlMenu.add(exitMenuItem);
        menuBar.add(controlMenu);

        JMenu helpMenu = new JMenu("Help");
        JMenuItem instructionMenuItem = new JMenuItem("Instructions");
        instructionMenuItem.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                instructions();
            }
        });
        helpMenu.add(instructionMenuItem);
        menuBar.add(helpMenu);

        return  menuBar;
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
        setJMenuBar(createMenuBar());
        setVisible(true);
    }

    public void setPlayerName(String name){
        playerName = name;
        setTitle("Tic Tac Toe-Player: " + playerName);
        messageTitle.setText("Welcome " + playerName);
        ((ChessBoard)chessBoard).allCanPress();
    }

    public MyFrame() {
        frameHeight = 800;
        frameWidth = 800;

        scorePanel = new ScorePanel();
        messageTitle = new JLabel("Enter your player name…");
        messageTitle.setFont(new Font("Arial", Font.BOLD, 20));
        messagePanlel =  new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanlel.add(messageTitle);
        messagePanlel.setVisible(true);
        chessBoard = new ChessBoard(this, scorePanel);
        ((ChessBoard)chessBoard).myWait();
        bottomPanel = new BottomPanel(this);
        nowPlayer = PLAYER;
        setFrame();
    }
}
