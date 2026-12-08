import javax.swing.*;
import java.awt.*;
import java.util.ArrayList;

public class ChessBoard extends JPanel {
    private JFrame frame;
    private JPanel scorePanel;
    private final int DRAW = 0;
    private final int NONE = Block.NONE;
    private final int X = MyFrame.X;
    private final int O = MyFrame.O;
    private final int NOTOVER = 3;
    private Player player;
    ArrayList<ArrayList<Block>> blocks;

    public void cleanBlocks(){
        System.out.println("Player" + player.playerNumber + " clean all block");
        for(int i = 0; i < 3; i++){
            for(int j = 0; j < 3; j++){
                blocks.get(i).get(j).clean();
            }
        }
    }

    public void allCantPress(){
        System.out.println("Player" + player.playerNumber + " set all blocks's canPress False");
        for(int i = 0; i < 3; i++){
            for(int j = 0; j < 3; j++){
                blocks.get(i).get(j).cannotPress();
            }
        }
    }

    public void allCanPress(){
        System.out.println("Player" + player.playerNumber + " set all blocks's canPress True");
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
                GameOver.OWins(frame, ((ScorePanel) scorePanel), this, player);
                return O;
            }
            if(isXLine || isXColumn){
                GameOver.XWins(frame, ((ScorePanel) scorePanel), this, player);
                return X;
            }
            if(blocks.get(i).get(i).getState() != O) isODiagonal = false;
            if(blocks.get(i).get(i).getState() != X) isXDiagonal = false;
            if(blocks.get(i).get(2-i).getState() != O) isOAntiDiagonal = false;
            if(blocks.get(i).get(2-i).getState() != X) isXAntiDiagonal = false;
        }
        if(isDraw){
            GameOver.draws(frame, ((ScorePanel) scorePanel), this, player);
            return DRAW;
        }
        if(isODiagonal || isOAntiDiagonal){
            GameOver.OWins(frame, ((ScorePanel) scorePanel), this, player);
            return O;
        }
        if(isXDiagonal || isXAntiDiagonal){
            GameOver.XWins(frame, ((ScorePanel) scorePanel), this, player);
            return X;
        }
        return NOTOVER;
    }

    public void pressAt(int[] coordinate){
        blocks.get(coordinate[0]).get(coordinate[1]).pressBlock(this, player, true);
    }

    public ChessBoard(JFrame frame,JPanel scorePanel, Player player) {
        this.frame = frame;
        this.player = player;
        this.scorePanel = scorePanel;
        setLayout(new GridLayout(3,3));
        blocks = new ArrayList<>();
        for(int i=0;i<3;i++){
            blocks.add(new ArrayList<>());
            for(int j=0;j<3;j++){
                blocks.get(i).add(new Block(frame, this, new int[]{i,j}, player));
                add(blocks.get(i).get(j));
            }
        }
    }
}
