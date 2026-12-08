import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.util.concurrent.atomic.AtomicBoolean;

/**
 * Represents a single cell (block) on the Tic-Tac-Toe board.
 * <p>
 * Each {@code Block} is a JButton that displays either "X", "O", or nothing,
 * and responds to user clicks based on game state and turn permissions.
 * </p>
 */
public class Block extends JButton {
    /**
     * Constant indicating an empty block.
     */
    public static final int NONE = 0;
    /**
     * Constant representing the 'O' mark, inherited from {@link MyFrame#O}.
     */
    public static final int O = MyFrame.O;
    /**
     * Constant representing the 'X' mark, inherited from {@link MyFrame#X}.
     */
    public static final int X = MyFrame.X;

    private int state;
    private final AtomicBoolean canPress;
    private final int[] coordinate;

    /**
     * Returns the current state of this block.
     *
     * @return the state, which is one of {@link #NONE}, {@link #O}, or {@link #X}.
     */
    public int getState() {
        return state;
    }

    /**
     * Enables this block for pressing if it is currently empty.
     * <p>
     * This method is typically called when it becomes the player's turn.
     * </p>
     */
    public void canPress() {
        if (state == NONE) {
            canPress.set(true);
        }
    }

    /**
     * Disables this block from being pressed.
     * <p>
     * This method is typically called during the opponent's turn or after the game ends.
     * </p>
     */
    public void cannotPress() {
        canPress.set(false);
    }

    /**
     * Attempts to press this block as part of a player move.
     * <p>
     * If allowed (based on {@code canPress} flag and empty state), it updates the block's symbol,
     * notifies the {@link Player}, and checks if the game has ended.
     * </p>
     *
     * @param chessBoard the chess board containing this block.
     * @param player     the player attempting the move.
     * @param force      if {@code true}, bypasses the {@code canPress} check (used for replaying opponent moves).
     * @return {@code true} if the move resulted in a game-over condition (win/draw); {@code false} otherwise.
     */
    public boolean pressBlock(ChessBoard chessBoard, Player player, boolean force) {
        int nowPlayer = player.nowTurn;
        if ((canPress.get() || force) && state == NONE) {
            state = nowPlayer;
            setText(nowPlayer == O ? "O" : "X");
            if (player.playerNumber == player.nowTurn) {
                player.playerPress(coordinate);
            }
            // Assuming ChessBoard.checkOver() returns 3 if game is not over
            return chessBoard.checkOver() != 3;
        }
        return false;
    }

    /**
     * Resets this block to its initial empty state.
     * <p>
     * Clears the displayed text and disables interaction.
     * </p>
     */
    public void clean() {
        state = NONE;
        setText("");
        canPress.set(false);
    }

    /**
     * Constructs a new {@code Block} at the specified coordinate.
     *
     * @param frame       the parent frame (unused in logic but retained for compatibility).
     * @param chessBoard  the chess board this block belongs to.
     * @param coordinate  a two-element array [row, col] indicating the block's position (0–2).
     * @param player      the associated player instance used for move handling.
     */
    public Block(JFrame frame, ChessBoard chessBoard, int[] coordinate, Player player) {
        this.coordinate = coordinate.clone(); // defensive copy
        this.canPress = new AtomicBoolean(false);
        this.state = NONE;

        Font font = new Font("Arial", Font.BOLD, 150);
        setFont(font);
        setLayout(new GridLayout(4, 2));

        addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                if (pressBlock(chessBoard, player, false)) {
                    chessBoard.allCantPress();
                }
            }
        });
    }
}