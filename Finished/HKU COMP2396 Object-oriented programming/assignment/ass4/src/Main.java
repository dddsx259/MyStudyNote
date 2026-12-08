import javax.swing.*;

/**
 * The entry point of the Tic-Tac-Toe desktop application.
 */
public class Main {
    /**
     * Launches the Tic-Tac-Toe game application.
     *
     * @param args command-line arguments (unused)
     */
    public static void main(String[] args) {
        // Ensure the GUI is created and updated on the EDT
        SwingUtilities.invokeLater(() -> {
            JFrame frame = new MyFrame();
        });
    }
}