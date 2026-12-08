import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.util.concurrent.atomic.AtomicBoolean;

public class Block extends JButton{
    public static final int NONE = 0;
    public static final int O = MyFrame.O;
    public static final int X =  MyFrame.X;
    private final Font font = new Font("Arial", Font.BOLD, 150);
    private final int NOTOVER = 3;
    private int state;
    private AtomicBoolean canPress;
    private int[] coordinate;
    Player player;

    public int getState(){
        return state;
    }

    public void canPress(){
        System.out.println("Player" + player.playerNumber + "'s Block at(" + coordinate[0] + ", " + coordinate[1] + ") can press, state: " + state);
        if(state == NONE) {
            canPress.set(true);
            System.out.println("we set canPress to: " + canPress.get());
        }
    }

    public void cannotPress(){
        System.out.println("Player" + player.playerNumber + "'s Block at(" + coordinate[0] + ", " + coordinate[1] + ") cannot press, state: " + state);
        canPress.set(false);
    }

    public boolean pressBlock(ChessBoard chessBoard, Player player, boolean force){
        System.out.println("Now player: player" + player.playerNumber + ", block can press?: " + canPress);
        int nowPlayer = player.nowTurn;
        if((canPress.get() || force) && state == NONE){
            state = nowPlayer;
            if(nowPlayer == O){
                setText("O");
            }
            else{
                setText("X");
            }
            if(player.playerNumber == player.nowTurn)player.playerPress(coordinate);
            if(chessBoard.checkOver() != NOTOVER)return true;
        }
        return false;
    }

    public void clean(){
        System.out.println("Player" + player.playerNumber + "'s Block at(" + coordinate[0] + ", " + coordinate[1] + ") cleaning");
        state = NONE;
        setText("");
        canPress.set(false);
    }

    public Block(JFrame frame, ChessBoard chessBoard, int[] coordinate, Player player) {
        canPress = new AtomicBoolean(false);
        state = NONE;
        this.player = player;
        this.coordinate = coordinate;
        setFont(font);
        setLayout(new GridLayout(4, 2));
        addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                if(pressBlock(chessBoard, player, false))chessBoard.allCantPress();
            }
        });
    }
}
