import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

/**
 * Utility class that handles the display of game-over dialogs and triggers post-game cleanup
 * in a Tic-Tac-Toe application. This class provides static methods to announce wins, losses,
 * or draws, update the score panel, and reset the game board.
 */
public class GameOver {

    private static int dialogWidth = 200;
    private static int dialogHeight = 100;
    private static int messageLabelWidth = 200;
    private static int messageLabelHeight = 50;
    private static Font messageFont = new Font("Arial", Font.BOLD, 25);

    /**
     * Displays a modal "Game Over" dialog with a custom message and an "Yes" button to dismiss it.
     * The dialog is centered on the screen, always on top, and blocks interaction with the parent frame
     * until dismissed.
     *
     * @param frame   the parent {@link JFrame} used as the owner of the dialog
     * @param message the message to display in the dialog (e.g., "Player wins!")
     */
    private static void createDialogWith(JFrame frame, String message) {
        JLabel messageLabel = new JLabel(message);
        messageLabel.setFont(messageFont);
        JButton yesButton = new JButton("Yes");
        JDialog dialog = new JDialog(frame, "Game Over", true);
        dialog.setDefaultCloseOperation(JDialog.DISPOSE_ON_CLOSE);
        dialog.setResizable(true);
        dialog.setAlwaysOnTop(true);
        dialog.setLocationRelativeTo(null);
        dialog.setLayout(new BorderLayout());
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JPanel messagePanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanel.add(messageLabel);
        messagePanel.setSize(messageLabelWidth, messageLabelHeight);
        buttonPanel.add(yesButton);
        yesButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                dialog.dispose();
            }
        });
        yesButton.setSize(60, 50);

        dialog.add(messagePanel, BorderLayout.NORTH);
        dialog.add(buttonPanel, BorderLayout.SOUTH);
        dialog.setSize(dialogWidth, dialogHeight);

        dialog.setVisible(true);
    }

    /**
     * Resets the game board by clearing all blocks to their initial empty state.
     * This method is called after a game concludes to prepare for a new round.
     *
     * @param frame        the main application window (unused in this implementation but retained for consistency)
     * @param scorePanel   the score tracking panel (unused here but passed for uniformity across callbacks)
     * @param chessBoard   the game board to be reset
     */
    private static void cleanChessBoard(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard) {
        chessBoard.cleanBlocks();
    }

    /**
     * Handles the event when the human player wins the game.
     * Displays a "Player wins!" dialog, increments the player's win count in the score panel,
     * and resets the game board for a new round.
     *
     * @param frame       the main application window used as the dialog owner
     * @param scorePanel  the panel responsible for tracking and displaying game scores
     * @param chessBoard  the current game board to be cleared after the game ends
     */
    public static void playerWins(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard) {
        createDialogWith(frame, "Player wins!");
        scorePanel.playerWins();
        cleanChessBoard(frame, scorePanel, chessBoard);
    }

    /**
     * Handles the event when the computer wins the game.
     * Displays a "Computer wins!" dialog, increments the computer's win count in the score panel,
     * and resets the game board for a new round.
     *
     * @param frame       the main application window used as the dialog owner
     * @param scorePanel  the panel responsible for tracking and displaying game scores
     * @param chessBoard  the current game board to be cleared after the game ends
     */
    public static void computerWins(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard) {
        createDialogWith(frame, "Computer wins!");
        scorePanel.computerWins();
        cleanChessBoard(frame, scorePanel, chessBoard);
    }

    /**
     * Handles the event when the game ends in a draw.
     * Displays an "It's a draw!" dialog, increments the draw count in the score panel,
     * and resets the game board for a new round.
     *
     * @param frame       the main application window used as the dialog owner
     * @param scorePanel  the panel responsible for tracking and displaying game scores
     * @param chessBoard  the current game board to be cleared after the game ends
     */
    public static void draws(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard) {
        createDialogWith(frame, "It's a draw!");
        scorePanel.draws();
        cleanChessBoard(frame, scorePanel, chessBoard);
    }
}