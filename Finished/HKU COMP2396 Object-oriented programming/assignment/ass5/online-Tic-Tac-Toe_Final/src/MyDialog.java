import javax.swing.*;
import java.awt.*;

/**
 * Utility class for displaying modal dialogs in the Tic-Tac-Toe game.
 * <p>
 * Provides standardized dialog boxes for game outcomes (win, lose, draw),
 * instructions, and opponent disconnection events.
 * All dialogs are modal, centered on the parent frame, and block interaction
 * with the main window until dismissed.
 * </p>
 */
public class MyDialog {

    /**
     * Constant representing Player 1.
     */
    public static int PLAYER1 = 0;

    /**
     * Constant representing Player 2.
     */
    public static int PLAYER2 = 1;

    private static final Font messageFont = new Font("Arial", Font.PLAIN, 17);

    /**
     * Creates a basic modal dialog with a given message.
     *
     * @param frame   the parent frame; used for modality and positioning.
     * @param message the message to display (HTML formatting supported).
     * @return a configured {@link JDialog} instance, not yet visible.
     */
    private static JDialog createDialog(JFrame frame, String message) {
        JLabel messageLabel = new JLabel(message);
        messageLabel.setFont(messageFont);
        JDialog dialog = new JDialog(frame, "Game Over", true);
        dialog.setDefaultCloseOperation(JDialog.DISPOSE_ON_CLOSE);
        dialog.setResizable(true);
        dialog.setAlwaysOnTop(true);
        dialog.setLocationRelativeTo(null);
        dialog.setLayout(new BorderLayout());
        JPanel messagePanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanel.add(messageLabel);
        dialog.add(messagePanel, BorderLayout.CENTER);
        return dialog;
    }

    /**
     * Creates a button panel with a single "Yes" button that closes the dialog.
     *
     * @param dialog the dialog to be disposed when the button is clicked.
     * @return a {@link JPanel} containing the "Yes" button.
     */
    private static JPanel create1ButtonPanel(JDialog dialog) {
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JButton YesButton = new JButton("Yes");
        YesButton.addActionListener(e -> dialog.dispose());
        buttonPanel.add(YesButton);
        return buttonPanel;
    }

    /**
     * Creates a button panel with "Yes" and "No" options for post-game actions.
     * <p>
     * - "Yes" triggers a game restart via {@link Player#playerRestartGame()}.
     * - "No" exits the game via {@link Player#playerExitGame()}.
     * </p>
     *
     * @param dialog      the dialog to dispose after action.
     * @param frame       the main application window (unused directly but retained for context).
     * @param chessBoard  the game board (retained for potential future use).
     * @param player      the local player instance used to handle restart/exit logic.
     * @return a {@link JPanel} containing both buttons.
     */
    private static JPanel create2ButtonPanel(JDialog dialog, JFrame frame, JPanel chessBoard, Player player) {
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JButton YesButton = new JButton("Yes");
        JButton NoButton = new JButton("No");

        YesButton.addActionListener(e -> {
            player.playerRestartGame();
            dialog.dispose();
        });

        NoButton.addActionListener(e -> {
            player.playerExitGame();
            dialog.dispose();
        });

        buttonPanel.add(YesButton);
        buttonPanel.add(NoButton);
        return buttonPanel;
    }

    /**
     * Displays the game instructions in a modal dialog.
     * <p>
     * The message includes rules about valid moves, turn switching,
     * and game-ending conditions.
     * </p>
     *
     * @param frame the parent frame for dialog modality and positioning.
     */
    public static void instructions(JFrame frame) {
        JDialog jDialog = createDialog(frame,
                "<html>" +
                        "Some information about the game:<br>" +
                        "- The move is not occupied by any mark<br>" +
                        "- The move is made in the player's turn.<br>" +
                        "- The move is made within the 3 x 3 board.<br><br>" +
                        "The game would continue and switch among the opposite player until it reaches either one of the following conditions:<br>" +
                        "&nbsp;&nbsp;&nbsp;- Player 1 wins.<br>" +
                        "&nbsp;&nbsp;&nbsp;- Player 2 wins.<br>" +
                        "&nbsp;&nbsp;&nbsp;- Draw." +
                        "&nbsp;&nbsp;&nbsp;- One of the players leaves the game.<br>" +
                        "</html>");
        jDialog.add(create1ButtonPanel(jDialog), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }

    /**
     * Displays a "Win" dialog offering to play again.
     *
     * @param frame      the parent frame.
     * @param chessBoard the current game board (passed for consistency; may be used in extended logic).
     * @param player     the local player, used to handle restart or exit.
     */
    public static void win(JFrame frame, JPanel chessBoard, Player player) {
        JDialog jDialog = createDialog(frame, "Congratulations! You Win! Do you want to play again?");
        jDialog.add(create2ButtonPanel(jDialog, frame, chessBoard, player), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }

    /**
     * Displays a "Lose" dialog offering to play again.
     *
     * @param frame      the parent frame.
     * @param chessBoard the current game board.
     * @param player     the local player, used to handle restart or exit.
     */
    public static void lose(JFrame frame, JPanel chessBoard, Player player) {
        JDialog jDialog = createDialog(frame, "You Lose. Do you want to play again?");
        jDialog.add(create2ButtonPanel(jDialog, frame, chessBoard, player), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }

    /**
     * Displays a "Draw" dialog offering to play again.
     *
     * @param frame      the parent frame.
     * @param chessBoard the current game board.
     * @param player     the local player, used to handle restart or exit.
     */
    public static void draw(JFrame frame, JPanel chessBoard, Player player) {
        JDialog jDialog = createDialog(frame, "It's a draw! Play again?");
        jDialog.add(create2ButtonPanel(jDialog, frame, chessBoard, player), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }

    /**
     * Displays a notification that the opponent has left the game,
     * then terminates the application upon clicking "OK".
     *
     * @param frame  the parent frame.
     * @param player the local player, used to trigger clean exit logic before shutdown.
     */
    public static void opponentExit(JFrame frame, Player player) {
        JDialog jDialog = createDialog(frame, "Your opponent exit. Goodbye!");
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JButton OKButton = new JButton("OK");
        OKButton.addActionListener(e -> {
            jDialog.dispose();
            player.playerExitGame();
            System.exit(0);
        });
        buttonPanel.add(OKButton);
        jDialog.add(buttonPanel, BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }
}