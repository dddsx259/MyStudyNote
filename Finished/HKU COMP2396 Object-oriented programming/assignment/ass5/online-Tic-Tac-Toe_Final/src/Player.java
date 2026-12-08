import javax.swing.*;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.awt.Frame;
import java.io.*;
import java.net.ServerSocket;
import java.net.Socket;
import java.util.concurrent.atomic.AtomicBoolean;

import static java.lang.Thread.sleep;

/**
 * Represents a player in a networked Tic-Tac-Toe game.
 * <p>
 * This class handles the game logic, network communication, and GUI interaction for a single player.
 * It supports both server (Player 1) and client (Player 2) roles based on the player number.
 * </p>
 */
public class Player {
    private final static int O = MyFrame.O;
    private final static int X = MyFrame.X;
    /**
     * Constant representing Player 1 (X).
     */
    public final static int PLAYER1 = X;
    /**
     * Constant representing Player 2 (O).
     */
    public final static int PLAYER2 = O;
    private final static int port = 5090;
    private Socket socket;
    private ServerSocket serverSocket;
    private BufferedReader bufferedReader;
    private BufferedWriter bufferedWriter;
    private final JFrame frame;
    private final JPanel chessBoard;
    private String msg;
    private int state;
    private final static int INPUTNAME = 0;
    private final static int GAMETIME = 1;
    private final static int GAMEOVER = 2;
    private final AtomicBoolean playerInputName;
    private final AtomicBoolean opponentInputName;
    private final AtomicBoolean playerWantRestart;
    private final AtomicBoolean opponentWantRestart;
    /**
     * The identifier of this player: either {@link #PLAYER1} or {@link #PLAYER2}.
     */
    public int playerNumber;
    /**
     * Indicates whose turn it is. Value is either {@link #PLAYER1} or {@link #PLAYER2}.
     */
    public int nowTurn;

    /**
     * Notifies that this player has set their name and sends a message to the opponent.
     */
    public void playerHaveSetName() {
        this.playerInputName.set(true);
        sendMessage("Player have set Name.");
    }

    /**
     * Handles the event where the opponent has set their name.
     */
    private void opponentHaveSetName() {
        this.opponentInputName.set(true);
    }

    /**
     * Handles the event where the opponent has exited the game.
     * Sets the game state to {@link #GAMEOVER} and displays a dialog.
     */
    private void opponentExitGame() {
        state = GAMEOVER;
        MyDialog.opponentExit(frame, this);
    }

    /**
     * Starts the game after both players have input their names.
     * Initializes turn logic and enables/disables board interaction accordingly.
     */
    public void startGame() {
        state = GAMETIME;
        playerWantRestart.set(false);
        opponentWantRestart.set(false);
        nowTurn = PLAYER1;
        if (playerNumber == PLAYER1) {
            playerTurn();
        } else {
            opponentTurn();
        }
    }

    /**
     * Requests a game restart from this player's side and notifies the opponent.
     */
    public void playerRestartGame() {
        playerWantRestart.set(true);
        sendMessage("Restart");
    }

    /**
     * Handles the opponent's request to restart the game.
     */
    public void opponentRestartGame() {
        opponentWantRestart.set(true);
    }

    /**
     * Exits the game gracefully by sending an "Exit" message, closing the window,
     * and terminating network connections.
     *
     * @throws RuntimeException if an I/O error occurs while sending the exit message.
     */
    public void playerExitGame() {
        try {
            sendMessage("Exit");
        } catch (Exception e) {
            throw new RuntimeException(e);
        }finally {
            frame.dispose();
            closeConnections();
        }
    }

    /**
     * Ends the current game and waits for both players to agree on restarting.
     * Sets the game state to {@link #GAMEOVER}.
     */
    public void gameOver() {
        state = GAMEOVER;
        waitForAllWantRestartThread();
    }

    /**
     * Switches the game state to this player's turn.
     * Enables all chess board buttons for interaction.
     */
    private void playerTurn() {
        nowTurn = playerNumber;
        ((ChessBoard) chessBoard).allCanPress();
    }

    /**
     * Switches the game state to the opponent's turn.
     * Disables all chess board buttons to prevent player interaction.
     */
    private void opponentTurn() {
        nowTurn = (playerNumber == PLAYER1) ? PLAYER2 : PLAYER1;
        ((ChessBoard) chessBoard).allCantPress();
    }

    /**
     * Handles a move made by this player on the chess board.
     *
     * @param coordinate an array of two integers representing the row and column (0–2) of the pressed cell.
     */
    public void playerPress(int[] coordinate) {
        sendMessage("" + coordinate[0] + coordinate[1]);
        opponentTurn();
    }

    /**
     * Processes a move received from the opponent.
     *
     * @param coordinate an array of two integers representing the row and column (0–2) of the opponent's move.
     */
    private void opponentPress(int[] coordinate) {
        ((ChessBoard) chessBoard).pressAt(coordinate);
        playerTurn();
    }

    /**
     * Sends a message to the opponent over the network connection.
     *
     * @param message the string message to send.
     * @throws RuntimeException if an I/O error occurs during writing.
     */
    private void sendMessage(String message) {
        try {
            bufferedWriter.write(message);
            bufferedWriter.newLine();
            bufferedWriter.flush();
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }

    /**
     * Starts a background thread to continuously receive and process messages from the opponent.
     * Supported messages include:
     * <ul>
     *   <li>"Player have set Name."</li>
     *   <li>"Exit"</li>
     *   <li>"Restart"</li>
     *   <li>Two-digit coordinates (e.g., "12")</li>
     * </ul>
     * Invalid messages are ignored.
     *
     * @throws RuntimeException if an I/O or interruption error occurs during message reading.
     */
    private void receiveMessageThread() {
        new Thread(() -> {
            try {
                while (true) {
                    sleep(100);
                    msg = bufferedReader.readLine();
                    if (msg == null) {
                        continue;
                    } else if (msg.equals("Player have set Name.")) {
                        opponentHaveSetName();
                    } else if (msg.equals("Exit")) {
                        opponentExitGame();
                    } else if (msg.equals("Restart")) {
                        opponentRestartGame();
                    } else if (
                            msg.charAt(0) - '0' >= 0
                                    && msg.charAt(0) - '0' < 3
                                    && msg.charAt(1) - '0' >= 0
                                    && msg.charAt(1) - '0' < 3
                                    && state == GAMETIME) {
                        opponentPress(new int[]{msg.charAt(0) - '0', msg.charAt(1) - '0'});
                    }
                }
            } catch (IOException | InterruptedException e) {
                throw new RuntimeException(e);
            }
        }).start();
    }

    /**
     * Starts a background thread that waits until both players have set their names,
     * then initiates the game.
     *
     * @throws RuntimeException if the thread is interrupted while waiting.
     */
    private void waitForAllInputNameThread() {
        new Thread(() -> {
            while (!(playerInputName.get() && opponentInputName.get())) {
                try {
                    sleep(100);
                } catch (InterruptedException e) {
                    throw new RuntimeException(e);
                }
            }
            startGame();
        }).start();
    }

    /**
     * Starts a background thread that waits until both players request a restart,
     * then starts a new game.
     *
     * @throws RuntimeException if the thread is interrupted while waiting.
     */
    private void waitForAllWantRestartThread() {
        new Thread(() -> {
            while (!(playerWantRestart.get() && opponentWantRestart.get())) {
                try {
                    sleep(100);
                } catch (InterruptedException e) {
                    throw new RuntimeException(e);
                }
            }
            startGame();
        }).start();
    }

    /**
     * Initializes input/output streams and starts necessary background threads
     * for message handling and synchronization.
     *
     * @throws RuntimeException if an I/O error occurs during stream setup.
     */
    private void setup() {
        try {
            InputStream inputStream = socket.getInputStream();
            OutputStream outputStream = socket.getOutputStream();
            bufferedReader = new BufferedReader(new InputStreamReader(inputStream));
            bufferedWriter = new BufferedWriter(new OutputStreamWriter(outputStream));
            receiveMessageThread();
            waitForAllInputNameThread();
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }

    /**
     * Closes the socket and server socket connections if they are open.
     *
     * @throws RuntimeException if an I/O error occurs during closure.
     */
    private void closeConnections() {
        try {
            if (socket != null) {
                socket.close();
            }
            if (serverSocket != null) {
                serverSocket.close();
            }
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }

    /**
     * Constructs a new {@code Player} instance and initializes the game environment.
     * <p>
     * If {@code playerNumber} is {@link #PLAYER1}, this player acts as the server.
     * Otherwise, it acts as the client connecting to localhost.
     * </p>
     *
     * @param playerNumber the player identifier; must be either {@link #PLAYER1} or {@link #PLAYER2}.
     */
    public Player(int playerNumber) {
        this.playerNumber = playerNumber;
        this.playerInputName = new AtomicBoolean(false);
        this.opponentInputName = new AtomicBoolean(false);
        playerWantRestart = new AtomicBoolean(false);
        opponentWantRestart = new AtomicBoolean(false);
        this.msg = null;
        this.state = INPUTNAME;
        if (playerNumber == X) {
            try {
                this.serverSocket = new ServerSocket(port);
                new Thread(() -> {
                    try {
                        this.socket = serverSocket.accept();
                        setup();
                    } catch (Exception e) {
                        throw new RuntimeException(e);
                    }
                }).start();
            } catch (IOException e) {
                throw new RuntimeException(e);
            }
        } else {
            new Thread(() -> {
                try {
                    sleep(1000);
                    this.socket = new Socket("127.0.0.1", port);
                    setup();
                } catch (Exception e) {
                    throw new RuntimeException(e);
                }
            }).start();
        }

        frame = new MyFrame(this);

        frame.setDefaultCloseOperation(JFrame.DISPOSE_ON_CLOSE);
        frame.addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosed(WindowEvent e) {
                playerExitGame();
                playerExitGame();

                Frame[] frames = Frame.getFrames();
                boolean hasVisibleFrames = false;

                for (Frame f : frames) {
                    if (f.isVisible() && f != frame) {
                        hasVisibleFrames = true;
                        break;
                    }
                }
                if (!hasVisibleFrames) {
                    closeConnections();
                    System.exit(0);
                }
            }
        });

        frame.setVisible(true);
        chessBoard = ((MyFrame) frame).getChessBoard();
        ((ChessBoard) chessBoard).allCantPress();
    }
}