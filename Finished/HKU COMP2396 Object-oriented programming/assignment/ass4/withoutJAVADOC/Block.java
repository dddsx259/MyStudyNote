import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class Block extends JButton{
    public static final int NONE = 0;
    public static final int O = 1;
    public static final int X = 2;
    private final int NOTOVER = 3;
    private int state;
    private int buttonHeight;
    private int buttonWidth;
    private boolean canPress;
    private Font font = new Font("Arial", Font.BOLD, 150);

    public int getState(){
        return state;
    }

    public void canPress(){
        if(state == NONE)
            canPress = true;
    }

    public void cannotPress(){
        canPress = false;
    }

    public boolean pressBlock(int nowPlayer, ChessBoard chessBoard){
        if(canPress || nowPlayer == O){
            state = nowPlayer;
            if(nowPlayer == O){
                setText("O");
            }
            else{
                setText("X");
            }
            cannotPress();
            if(chessBoard.checkOver() != NOTOVER)return true;
        }
        return false;
    }

    public void clean(){
        state = NONE;
        setText("");
        canPress = false;
    }

    public Block(JFrame frame, ChessBoard chessBoard) {
        canPress = false;
        state = NONE;
        setFont(font);
        setLayout(new GridLayout(4, 2));
        addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                if(canPress) {
                    if(pressBlock(((MyFrame) frame).nowPlayer, chessBoard)) return;
                    chessBoard.myWait();
                    Timer timer = new Timer(2000, chessBoard.createComputerMove());
                    timer.setRepeats(false);
                    timer.start();
                }
            }
        });
    }
}
