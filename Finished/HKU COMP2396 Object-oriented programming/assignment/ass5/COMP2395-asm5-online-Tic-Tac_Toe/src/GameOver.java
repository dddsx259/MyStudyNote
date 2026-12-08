import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class GameOver{
    private final static int O = MyFrame.O;
    private final static int X = MyFrame.X;
    private static int dialogWidth = 200;
    private static int dialogHeight = 100;
    private static int messageLabelWidth = 200;
    private static int messageLabelHeight = 50;
    private static Font messageFont = new Font("Arial", Font.BOLD, 25);

    public static void XWins(JFrame frame, JPanel scorePanel, JPanel chessBoard, Player player){
        player.gameOver();
        ((ScorePanel)scorePanel).player1Wins();
        if(player.playerNumber == X) {
            MyDialog.win(frame, chessBoard, player);
        }
        else{
            MyDialog.lose(frame, chessBoard, player);
        }
        ((ChessBoard)chessBoard).cleanBlocks();
    }

    public static void OWins(JFrame frame, JPanel scorePanel, JPanel chessBoard, Player player){
        player.gameOver();
        ((ScorePanel)scorePanel).player2Wins();
        if(player.playerNumber == O) {
            MyDialog.win(frame, chessBoard, player);
        }
        else{
            MyDialog.lose(frame, chessBoard, player);
        }
        ((ChessBoard)chessBoard).cleanBlocks();
    }

    public static void draws(JFrame frame, JPanel scorePanel, JPanel chessBoard, Player player){
        player.gameOver();
        ((ScorePanel) scorePanel).draws();
        MyDialog.draw(frame, chessBoard, player);
    }

    private static void cleanChessBoard(JFrame frame, ChessBoard chessBoard){
        chessBoard.cleanBlocks();
    }
}
