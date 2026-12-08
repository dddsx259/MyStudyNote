import java.awt.*;
import java.awt.event.*;
import javax.swing.*;

/**
 * The main application window for the Tic-Tac-Toe game.
 */
public class MyFrame extends JFrame {

    public static final int PLAYER = Block.X;
    public static final int COMPUTER = Block.O;
    public int nowPlayer;

    private JPanel scorePanel;
    private JPanel messagePanlel;
    private JLabel messageTitle;
    private JPanel bottomPanel;
    private String playerName;
    private JPanel chessBoard;
    private int frameHeight = 800;
    private int frameWidth = 800;

    /**
     * Displays a modal dialog containing the game instructions.
     * The dialog explains valid moves and win/draw conditions, and includes a "Yes" button to close it.
     */
    private void instructions() {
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
            @Override
            public void actionPerformed(ActionEvent e) {
                instructionsDialog.dispose();
            }
        });
        yesButton.setPreferredSize(new Dimension(60, 20));
        instructionsDialog.pack();

        instructionsDialog.setVisible(true);
    }

    /**
     * Creates and returns the application's menu bar.
     *
     * @return a configured {@link JMenuBar} instance
     */
    private JMenuBar createMenuBar() {
        JMenuBar menuBar = new JMenuBar();

        JMenu controlMenu = new JMenu("Control");
        JMenuItem exitMenuItem = new JMenuItem("Exit");
        exitMenuItem.addActionListener(new ActionListener() {
            @Override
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
            @Override
            public void actionPerformed(ActionEvent e) {
                instructions();
            }
        });
        helpMenu.add(instructionMenuItem);
        menuBar.add(helpMenu);

        return menuBar;
    }

    /**
     * Configures and displays the main window.
     * Sets the title, size, default close operation, layout, and adds all UI components.
     * Also installs the menu bar and makes the frame visible.
     */
    private void setFrame() {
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

    /**
     * Initializes the player session with the given name.
     * Updates the window title and welcome message, and enables interaction with the game board.
     *
     * @param name the name entered by the human player
     */
    public void setPlayerName(String name) {
        playerName = name;
        setTitle("Tic Tac Toe - Player: " + playerName);
        messageTitle.setText("Welcome " + playerName);
        ((ChessBoard) chessBoard).allCanPress();
    }

    /**
     * Constructs a new {@code MyFrame} instance with default dimensions (800x800).
     *
     * The initial player is set to {@link #PLAYER} (X), but the board waits for name input before enabling moves.
     */
    public MyFrame() {
        scorePanel = new ScorePanel();
        messageTitle = new JLabel("Enter your player name…");
        messageTitle.setFont(new Font("Arial", Font.BOLD, 20));
        messagePanlel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanlel.add(messageTitle);
        chessBoard = new ChessBoard(this, scorePanel);
        ((ChessBoard) chessBoard).myWait();
        bottomPanel = new BottomPanel(this);
        nowPlayer = PLAYER;
        setFrame();
    }
}