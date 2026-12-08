import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

/**
 * Represents a single cell (block) in a Tic-Tac-Toe game board.
 * This class extends {@link JButton} to provide visual and interactive functionality
 * for player moves and game state management.
 */
public class Block extends JButton {

    /**
     * Constant representing an empty block with no mark.
     */
    public static final int NONE = 0;

    /**
     * Constant representing a block marked by player 'O'.
     */
    public static final int O = 1;

    /**
     * Constant representing a block marked by player 'X'.
     */
    public static final int X = 2;

    private final int NOTOVER = 3;

    private int state;
    private int buttonHeight;
    private int buttonWidth;
    private boolean canPress;
    private Font font = new Font("Arial", Font.BOLD, 150);

    /**
     * Returns the current state of this block.
     *
     * @return the state of the block, which is one of {@link #NONE}, {@link #O}, or {@link #X}
     */
    public int getState() {
        return state;
    }

    /**
     * Enables this block to be pressed if its current state is {@link #NONE}.
     * Sets {@code canPress} to {@code true} only when the block is unmarked.
     */
    public void canPress() {
        if (state == NONE)
            canPress = true;
    }

    /**
     * Disables this block from being pressed by setting {@code canPress} to {@code false}.
     */
    public void cannotPress() {
        canPress = false;
    }

    /**
     * Attempts to mark this block with the given player's symbol.
     * If allowed, updates the button text to "O" or "X", disables further presses,
     * and checks if the game has ended.
     *
     * @param nowPlayer   the current player making the move, either {@link #O} or {@link #X}
     * @param chessBoard  the game board managing the overall game state
     * @return {@code true} if the move resulted in a game-over condition; {@code false} otherwise
     */
    public boolean pressBlock(int nowPlayer, ChessBoard chessBoard) {
        if (canPress || nowPlayer == O) {
            state = nowPlayer;
            if (nowPlayer == O) {
                setText("O");
            } else {
                setText("X");
            }
            cannotPress();
            if (chessBoard.checkOver() != NOTOVER) return true;
        }
        return false;
    }

    /**
     * Resets this block to its initial empty state.
     * Clears the displayed text, resets the state to {@link #NONE}, and disables pressing.
     */
    public void clean() {
        state = NONE;
        setText("");
        canPress = false;
    }

    /**
     * Constructs a new {@code Block} instance associated with a game frame and board.
     * Initializes the block as non-pressable and empty, sets the display font,
     * and registers an action listener to handle user clicks and trigger game logic,
     * including computer moves after a delay if applicable.
     *
     * @param frame        the main application window containing the game
     * @param chessBoard   the game board that coordinates game state and win/draw checks
     */
    public Block(JFrame frame, ChessBoard chessBoard) {
        canPress = false;
        state = NONE;
        setFont(font);
        setLayout(new GridLayout(4, 2));
        addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                if (canPress) {
                    if (pressBlock(((MyFrame) frame).nowPlayer, chessBoard)) return;
                    chessBoard.myWait();
                    Timer timer = new Timer(2000, chessBoard.createComputerMove());
                    timer.setRepeats(false);
                    timer.start();
                }
            }
        });
    }
}