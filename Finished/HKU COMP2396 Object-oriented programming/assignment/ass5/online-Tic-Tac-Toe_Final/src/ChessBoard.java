import javax.swing.*;
import java.awt.*;
import java.util.ArrayList;

/**
 * Represents the 3x3 Tic-Tac-Toe game board composed of {@link Block} cells.
 * <p>
 * This panel manages the grid layout, handles win/draw detection,
 * and coordinates block interactions with the current {@link Player}.
 * It also integrates with the score display and game-over logic.
 * </p>
 */
public class ChessBoard extends JPanel {
    private final JFrame frame;
    private final JPanel scorePanel;
    private final int DRAW = 0;
    private final int NONE = Block.NONE;
    private final int X = MyFrame.X;
    private final int O = MyFrame.O;
    private final int NOTOVER = 3;
    private final Player player;
    ArrayList<ArrayList<Block>> blocks;

    /**
     * Resets all blocks on the board to their initial empty state.
     * <p>
     * Clears text and disables interaction for every cell.
     * </p>
     */
    public void cleanBlocks() {
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                blocks.get(i).get(j).clean();
            }
        }
    }

    /**
     * Disables user interaction for all blocks on the board.
     * <p>
     * Typically called when the game ends or during network synchronization.
     * </p>
     */
    public void allCantPress() {
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                blocks.get(i).get(j).cannotPress();
            }
        }
    }

    /**
     * Enables user interaction for all currently empty blocks.
     * <p>
     * Blocks that already contain 'X' or 'O' remain disabled.
     * This method is usually invoked at the start of a player's turn.
     * </p>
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
     * Checks the current board state to determine if the game has ended.
     * <p>
     * Evaluates rows, columns, and both diagonals for wins by 'X' or 'O',
     * and checks for a draw if the board is full with no winner.
     * If a terminal state is detected, it triggers the appropriate
     * {@link GameOver} handler and updates the score panel.
     * </p>
     *
     * @return one of the following:
     *         {@link #X} if X wins,
     *         {@link #O} if O wins,
     *         {@link #DRAW} if the game ends in a tie,
     *         or {@link #NOTOVER} if the game should continue.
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
                if (blocks.get(i).get(j).getState() == NONE) {
                    isDraw = false;
                }
            }

            if (isOLine || isOColumn) {
                GameOver.OWins(frame, scorePanel, this, player);
                return O;
            }
            if (isXLine || isXColumn) {
                GameOver.XWins(frame, scorePanel, this, player);
                return X;
            }

            if (blocks.get(i).get(i).getState() != O) isODiagonal = false;
            if (blocks.get(i).get(i).getState() != X) isXDiagonal = false;
            if (blocks.get(i).get(2 - i).getState() != O) isOAntiDiagonal = false;
            if (blocks.get(i).get(2 - i).getState() != X) isXAntiDiagonal = false;
        }



        if (isODiagonal || isOAntiDiagonal) {
            GameOver.OWins(frame, scorePanel, this, player);
            return O;
        }
        if (isXDiagonal || isXAntiDiagonal) {
            GameOver.XWins(frame, scorePanel, this, player);
            return X;
        }
        if (isDraw) {
            GameOver.draws(frame, scorePanel, this, player);
            return DRAW;
        }
        return NOTOVER;
    }

    /**
     * Programmatically presses the block at the specified coordinate.
     * <p>
     * Used primarily for replaying remote moves (e.g., in networked play)
     * where the move should be applied without user interaction.
     * The {@code force} flag in {@link Block#pressBlock} is set to {@code true}.
     * </p>
     *
     * @param coordinate a two-element array {@code [row, col]} where
     *                   {@code 0 <= row, col <= 2}.
     */
    public void pressAt(int[] coordinate) {
        blocks.get(coordinate[0]).get(coordinate[1]).pressBlock(this, player, true);
    }

    /**
     * Constructs a new 3x3 Tic-Tac-Toe board.
     * <p>
     * Initializes all {@link Block} cells and adds them to the grid layout.
     * Each block is associated with the given frame, score panel, and player.
     * </p>
     *
     * @param frame       the main application window.
     * @param scorePanel  the panel used to display win/loss/draw statistics.
     * @param player      the local player instance managing turn and move logic.
     */
    public ChessBoard(JFrame frame, JPanel scorePanel, Player player) {
        this.frame = frame;
        this.player = player;
        this.scorePanel = scorePanel;
        setLayout(new GridLayout(3, 3));
        blocks = new ArrayList<>();

        for (int i = 0; i < 3; i++) {
            blocks.add(new ArrayList<>());
            for (int j = 0; j < 3; j++) {
                blocks.get(i).add(new Block(frame, this, new int[]{i, j}, player));
                add(blocks.get(i).get(j));
            }
        }
    }
}