import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.util.ArrayList;
import java.util.Random;

/**
 * Represents the 3x3 Tic-Tac-Toe game board composed of {@link Block} cells.
 * This panel manages game logic including move validation, win/draw detection,
 * computer AI moves, and coordination with UI elements such as score tracking
 * and game-over dialogs.
 */
public class ChessBoard extends JPanel {

    private JFrame frame;
    private JPanel scorePanel;
    private final int DRAW = 0;
    private final int NONE = Block.NONE;
    private final int O = Block.O;
    private final int X = Block.X;
    private final int NOTOVER = 3;
    ArrayList<ArrayList<Block>> blocks;

    /**
     * An {@link ActionListener} that executes a random valid move for the computer player (O).
     * After selecting an empty block, it simulates a press and re-enables user interaction
     * by calling {@link #allCanPress()}.
     */
    private class ComputerMove implements ActionListener {
        /**
         * Performs the computer's move by randomly selecting an empty block and marking it as 'O'.
         *
         * @param e the action event that triggered this move (typically from a {@link Timer})
         */
        @Override
        public void actionPerformed(ActionEvent e) {
            ArrayList<Block> emptyBlocks = new ArrayList<>();
            for (int i = 0; i < 3; i++)
                for (int j = 0; j < 3; j++)
                    if (blocks.get(i).get(j).getState() == NONE)
                        emptyBlocks.add(blocks.get(i).get(j));
            emptyBlocks.get((new Random()).nextInt(emptyBlocks.size())).pressBlock(O, ChessBoard.this);
            allCanPress();
        }
    }

    /**
     * Creates and returns a new {@link ComputerMove} action listener instance.
     * This is typically used to schedule the computer's turn via a {@link Timer}.
     *
     * @return a new {@code ComputerMove} instance ready to be used as an {@link ActionListener}
     */
    public ComputerMove createComputerMove() {
        return new ComputerMove();
    }

    /**
     * Resets all blocks on the board to their initial empty state.
     * Clears text, resets internal state to {@link Block#NONE}, and re-enables pressing
     * for all empty blocks via {@link #allCanPress()}.
     */
    public void cleanBlocks() {
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                blocks.get(i).get(j).clean();
            }
        }
        allCanPress();
    }

    /**
     * Temporarily disables all blocks on the board from being pressed.
     * Used during computer thinking time or other non-interactive phases.
     */
    public void myWait() {
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                blocks.get(i).get(j).cannotPress();
            }
        }
    }

    /**
     * Enables pressing only on blocks that are currently empty ({@link Block#NONE}).
     * Ensures players can only interact with unmarked cells.
     */
    public void allCanPress() {
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                if (blocks.get(i).get(j).getState() == NONE) {
                    blocks.get(i).get(j).canPress();
                }
            }
        }
    }

    /**
     * Checks whether the current game state has reached a terminal condition (win, draw, or ongoing).
     * Evaluates all rows, columns, and both diagonals for three-in-a-row.
     * If a win or draw is detected, it triggers the appropriate {@link GameOver} dialog
     * and updates the score via the associated {@link ScorePanel}.
     *
     * @return one of the following constants:
     *         {@link #O} if computer wins,
     *         {@link #X} if player wins,
     *         {@link #DRAW} if the game ends in a tie,
     *         or {@link #NOTOVER} if the game is still in progress
     */
    public int checkOver() {
        boolean isDraw = true;
        boolean isODiagonal = true;
        boolean isXDiagonal = true;
        boolean isOAntiDiagonal = true;
        boolean isXAntiDiagonal = true;

        for (int i = 0; i < 3; i++) {
            boolean isOLine = true;
            boolean isXLine = true;
            boolean isOColumn = true;
            boolean isXColumn = true;

            for (int j = 0; j < 3; j++) {
                if (blocks.get(i).get(j).getState() != O) {
                    isOLine = false;
                }
                if (blocks.get(j).get(i).getState() != O) {
                    isOColumn = false;
                }
                if (blocks.get(i).get(j).getState() != X) {
                    isXLine = false;
                }
                if (blocks.get(j).get(i).getState() != X) {
                    isXColumn = false;
                }
                if (blocks.get(i).get(j).getState() == NONE)
                    isDraw = false;
            }

            if (isOLine || isOColumn) {
                GameOver.computerWins(frame, ((ScorePanel) scorePanel), this);
                return O;
            }
            if (isXLine || isXColumn) {
                GameOver.playerWins(frame, ((ScorePanel) scorePanel), this);
                return X;
            }

            if (blocks.get(i).get(i).getState() != O) isODiagonal = false;
            if (blocks.get(i).get(i).getState() != X) isXDiagonal = false;
            if (blocks.get(i).get(2 - i).getState() != O) isOAntiDiagonal = false;
            if (blocks.get(i).get(2 - i).getState() != X) isXAntiDiagonal = false;
        }

        if (isDraw) {
            GameOver.draws(frame, ((ScorePanel) scorePanel), this);
            return DRAW;
        }

        if (isODiagonal || isOAntiDiagonal) {
            GameOver.computerWins(frame, ((ScorePanel) scorePanel), this);
            return O;
        }
        if (isXDiagonal || isXAntiDiagonal) {
            GameOver.playerWins(frame, ((ScorePanel) scorePanel), this);
            return X;
        }

        return NOTOVER;
    }

    /**
     * Constructs a new {@code ChessBoard} instance linked to the main application window and score panel.
     * Initializes a 3x3 grid of {@link Block} objects and adds them to this panel using a {@link GridLayout}.
     *
     * @param frame       the main game window ({@link JFrame}) used for modal dialogs and context
     * @param scorePanel  the panel responsible for displaying and updating player/computer scores
     */
    public ChessBoard(JFrame frame, JPanel scorePanel) {
        this.frame = frame;
        this.scorePanel = scorePanel;
        setLayout(new GridLayout(3, 3));
        blocks = new ArrayList<>();
        for (int i = 0; i < 3; i++) {
            blocks.add(new ArrayList<>());
            for (int j = 0; j < 3; j++) {
                blocks.get(i).add(new Block(frame, this));
                add(blocks.get(i).get(j));
            }
        }
    }
}