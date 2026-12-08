import java.awt.*;
import javax.swing.*;

/**
 * The main application window for the Tic-Tac-Toe game.
 * <p>
 * This frame contains panels for displaying messages, the game board, player scores,
 * and input controls. It integrates with a {@link Player} instance to manage game state
 * and user interaction.
 * </p>
 */
public class MyFrame extends JFrame {
    /**
     * Constant representing the 'X' mark.
     */
    public static final int X = 1;
    /**
     * Constant representing the 'O' mark.
     */
    public static final int O = 2;

    private final JPanel scorePanel;
    private final JPanel messagePanel; // Note: Typo in variable name retained for compatibility
    private final JLabel messageTitle;
    private final JPanel bottomPanel; // Input name and show current time
    private final JPanel chessBoard;
    private final Player player;
    private final int frameHeight;
    private final int frameWidth;

    /**
     * Creates and returns the menu bar for this frame.
     *
     * @return a new instance of {@link MyJMenuBar} associated with this frame.
     */
    private JMenuBar createMyJMenuBar() {
        return new MyJMenuBar(this);
    }

    /**
     * Configures and assembles the layout of this frame.
     * <p>
     * Sets the title, size, default close operation, layout manager,
     * and adds all sub-panels to their respective regions.
     * </p>
     */
    private void setFrame() {
        setTitle("Tic Tac Toe");
        setSize(frameWidth, frameHeight);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLayout(new BorderLayout());
        add(messagePanel, BorderLayout.NORTH);
        add(chessBoard, BorderLayout.CENTER);
        add(scorePanel, BorderLayout.EAST);
        add(bottomPanel, BorderLayout.SOUTH);
        setJMenuBar(createMyJMenuBar());
        setVisible(true);
    }

    /**
     * Sets the player's name in the UI and notifies the associated {@link Player} object.
     * <p>
     * Updates the window title and welcome message label, then triggers the player's
     * name confirmation logic.
     * </p>
     *
     * @param name the name entered by the player; must not be null.
     */
    public void setPlayerName(String name) {
        setTitle("Tic Tac Toe-Player" + player.playerNumber + ": " + name);
        messageTitle.setText("Welcome " + name);
        player.playerHaveSetName();
    }

    /**
     * Returns the chess board panel contained in this frame.
     *
     * @return the {@link JPanel} representing the game board (typically an instance of {@link ChessBoard}).
     */
    public JPanel getChessBoard() {
        return chessBoard;
    }

    /**
     * Constructs a new {@code MyFrame} instance associated with the given player.
     * <p>
     * Initializes all UI components including score panel, message area, chess board,
     * and bottom input panel, then configures and displays the window.
     * </p>
     *
     * @param player the {@link Player} instance that this frame represents; must not be null.
     */
    public MyFrame(Player player) {
        frameHeight = 800;
        frameWidth = 800;
        this.player = player;

        scorePanel = new ScorePanel();
        messageTitle = new JLabel("Enter your player name…");
        messageTitle.setFont(new Font("Arial", Font.BOLD, 20));
        messagePanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanel.add(messageTitle);
        messagePanel.setVisible(true);
        chessBoard = new ChessBoard(this, scorePanel, player);
        bottomPanel = new BottomPanel(this);
        setFrame();
    }
}