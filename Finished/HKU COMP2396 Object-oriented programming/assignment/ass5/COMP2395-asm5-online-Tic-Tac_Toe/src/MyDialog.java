import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class MyDialog {
    public static int PLAYER1 = 0;
    public static int PLAYER2 = 1;
    private static Font messageFont = new Font("Arial", Font.PLAIN, 17);

    private static JDialog createDialog(JFrame frame, String message){
        JLabel messageLabel = new JLabel(message);
        messageLabel.setFont(messageFont);
        JDialog dialog = new JDialog(frame, "Game Over", true);
        dialog.setDefaultCloseOperation(JDialog.DISPOSE_ON_CLOSE);
        dialog.setResizable(true);
        dialog.setAlwaysOnTop(true);
        dialog.setLocationRelativeTo(null);
        dialog.setLayout(new BorderLayout());
        JPanel messagePanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        messagePanel.add(messageLabel);
        dialog.add(messagePanel, BorderLayout.CENTER);

        return dialog;
    }

    private static JPanel create1ButtonPanel(JDialog dialog){
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JButton YesButton = new JButton("Yes");
        YesButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                dialog.dispose();
            }
        });
        buttonPanel.add(YesButton);
        return buttonPanel;
    }

    private static JPanel create2ButtonPanel(JDialog dialog, JFrame frame, JPanel chessBoard, Player player){
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JButton YesButton = new JButton("Yes");
        JButton NoButton = new JButton("No");
        YesButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                player.playerRestartGame();
                dialog.dispose();
            }
        });
        NoButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                player.playerExitGame();
                dialog.dispose();
            }
        });
        buttonPanel.add(YesButton);
        buttonPanel.add(NoButton);
        return buttonPanel;
    }

    public static void instructions(JFrame frame){
        JDialog jDialog = createDialog(frame,
                "<html>" +
                        "Some information about the game:<br>" +
                        "- The move is not occupied by any mark<br>" +
                        "- The move is made in the player's turn.<br>" +
                        "- The move is made within the 3 x 3 board.<br><br>" +
                        "The game would continue and switch among the opposite player until it reaches either one of the following conditions:<br>" +
                        "&nbsp;&nbsp;&nbsp;- Player 1 wins.<br>" +
                        "&nbsp;&nbsp;&nbsp;- Player 2 wins.<br>" +
                        "&nbsp;&nbsp;&nbsp;- Draw." +
                        "&nbsp;&nbsp;&nbsp;- One of the players leaves the game.<br>" +
                        "</html>");
        jDialog.add(create1ButtonPanel(jDialog), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }


    public static void win(JFrame frame, JPanel chessBoard, Player player){
        JDialog jDialog = createDialog(frame, "Congratulations! You Win! Do you want to play again?");
        jDialog.add(create2ButtonPanel(jDialog, frame, chessBoard, player), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);

    }

    public static void lose(JFrame frame, JPanel chessBoard, Player player){
        JDialog jDialog = createDialog(frame, "You Lose. Do you want to play again?");
        jDialog.add(create2ButtonPanel(jDialog, frame, chessBoard, player), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }

    public static void draw(JFrame frame, JPanel chessBoard, Player player){
        JDialog jDialog = createDialog(frame, "It's a draw! Play again?");
        jDialog.add(create2ButtonPanel(jDialog, frame, chessBoard, player), BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }

    public static void opponentExit(JFrame frame, Player player){
        JDialog jDialog = createDialog(frame, "Your opponent exit. Goodbye!");
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        JButton OKButton = new JButton("OK");
        OKButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                jDialog.dispose();
                player.playerExitGame();
                System.exit(0);
            }
        });
        buttonPanel.add(OKButton);
        jDialog.add(buttonPanel, BorderLayout.SOUTH);
        jDialog.pack();
        jDialog.setVisible(true);
    }
}
