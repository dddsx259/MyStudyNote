import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class GameOver{
    private static int dialogWidth = 200;
    private static int dialogHeight = 100;
    private static int messageLabelWidth = 200;
    private static int messageLabelHeight = 50;
    private static Font messageFont = new Font("Arial", Font.BOLD, 25);

    private static void createDialogWith(JFrame frame, String message){
        JLabel messageLabel = new JLabel(message);
        messageLabel.setFont(messageFont);
        JButton yesButton = new JButton("Yes");
        JDialog dialog = new JDialog(frame, "Game Over", true);
        dialog.setDefaultCloseOperation(JDialog.DISPOSE_ON_CLOSE);
        dialog.setResizable(true);
        dialog.setAlwaysOnTop(true);
        dialog.setLocationRelativeTo(null);
        dialog.setLayout(new BorderLayout());
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JPanel messagePanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanel.add(messageLabel);
        messagePanel.setSize(messageLabelWidth, messageLabelHeight);
        buttonPanel.add(yesButton);
        yesButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                dialog.dispose();
            }
        });
        yesButton.setSize(60,50);

        dialog.add(messagePanel, BorderLayout.NORTH);
        dialog.add(buttonPanel, BorderLayout.SOUTH);
        dialog.setSize(dialogWidth, dialogHeight);

        dialog.setVisible(true);
    }

    private static void cleanChessBoard(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard){
        chessBoard.cleanBlocks();
    }

    public static void playerWins(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard){
        createDialogWith(frame, "Player wins!");
        scorePanel.playerWins();
        cleanChessBoard(frame, scorePanel, chessBoard);
    }

    public static void computerWins(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard){
        createDialogWith(frame, "Computer wins!");
        scorePanel.computerWins();
        cleanChessBoard(frame, scorePanel, chessBoard);
    }

    public static void draws(JFrame frame, ScorePanel scorePanel, ChessBoard chessBoard){
        createDialogWith(frame, "It's a draw!");
        scorePanel.draws();
        cleanChessBoard(frame, scorePanel, chessBoard);
    }

}
