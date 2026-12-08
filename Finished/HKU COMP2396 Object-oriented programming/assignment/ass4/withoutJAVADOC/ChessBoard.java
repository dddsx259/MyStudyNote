import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.util.ArrayList;
import java.util.Random;

public class ChessBoard extends JPanel {
    private JFrame frame;
    private JPanel scorePanel;
    private final int DRAW = 0;
    private final int NONE = Block.NONE;
    private final int O = Block.O;
    private final int X = Block.X;
    private final int NOTOVER = 3;
    ArrayList<ArrayList<Block>> blocks;

    private class ComputerMove implements ActionListener {
        /**
         * @param e the event to be processed
         */
        @Override
        public void actionPerformed(ActionEvent e) {
            ArrayList<Block> emptyBlocks = new ArrayList<>();
            for(int i=0;i<3;i++)
                for(int j=0;j<3;j++)
                    if(blocks.get(i).get(j).getState() == NONE)
                        emptyBlocks.add(blocks.get(i).get(j));
            emptyBlocks.get((new Random()).nextInt(emptyBlocks.size())).pressBlock(O, ChessBoard.this);
            allCanPress();
        }
    }

    public ComputerMove createComputerMove() {
        return new ComputerMove();
    }

    public void cleanBlocks(){
        for(int i = 0; i < 3; i++){
            for(int j = 0; j < 3; j++){
                blocks.get(i).get(j).clean();
            }
        }
        allCanPress();
    }

    public void myWait(){
        for(int i = 0; i < 3; i++){
            for(int j = 0; j < 3; j++){
                blocks.get(i).get(j).cannotPress();
            }
        }
    }

    public void allCanPress(){
        for(int i = 0; i < 3; i++){
            for(int j = 0; j < 3; j++){
                if(blocks.get(i).get(j).getState() == NONE){
                    blocks.get(i).get(j).canPress();
                }
            }
        }
    }

    public int checkOver(){
        boolean isDraw = true;
        boolean isODiagonal = true;
        boolean isXDiagonal = true;
        boolean isOAntiDiagonal = true;
        boolean isXAntiDiagonal = true;
        for(int i=0;i<3;i++){
            boolean isOLine = true;
            boolean isXLine = true;
            boolean isOColumn = true;
            boolean isXColumn = true;
            for(int j=0;j<3;j++) {
                if (blocks.get(i).get(j).getState() != O){
                    isOLine = false;
                }
                if (blocks.get(j).get(i).getState() != O){
                    isOColumn = false;
                }
                if (blocks.get(i).get(j).getState() != X){
                    isXLine = false;
                }
                if (blocks.get(j).get(i).getState() != X){
                    isXColumn = false;
                }
                if(blocks.get(i).get(j).getState() == NONE)
                    isDraw = false;
            }
            if(isOLine || isOColumn){
                GameOver.computerWins(frame, ((ScorePanel) scorePanel), this);
                return O;
            }
            if(isXLine || isXColumn){
                GameOver.playerWins(frame, ((ScorePanel) scorePanel), this);
                return X;
            }
            if(blocks.get(i).get(i).getState() != O) isODiagonal = false;
            if(blocks.get(i).get(i).getState() != X) isXDiagonal = false;
            if(blocks.get(i).get(2-i).getState() != O) isOAntiDiagonal = false;
            if(blocks.get(i).get(2-i).getState() != X) isXAntiDiagonal = false;
        }
        if(isDraw){
            GameOver.draws(frame, ((ScorePanel) scorePanel), this);
            return DRAW;
        }
        if(isODiagonal || isOAntiDiagonal){
            GameOver.computerWins(frame, ((ScorePanel) scorePanel), this);
            return O;
        }
        if(isXDiagonal || isXAntiDiagonal){
            GameOver.playerWins(frame, ((ScorePanel) scorePanel), this);
            return X;
        }
        return NOTOVER;
    }

    public ChessBoard(JFrame frame, JPanel scorePanel) {
        this.frame = frame;
        this.scorePanel = scorePanel;
        setLayout(new GridLayout(3,3));
        blocks = new ArrayList<>();
        for(int i=0;i<3;i++){
            blocks.add(new ArrayList<>());
            for(int j=0;j<3;j++){
                blocks.get(i).add(new Block(frame, this));
                add(blocks.get(i).get(j));
            }
        }
    }
}
