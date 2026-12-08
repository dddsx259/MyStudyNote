import javax.swing.*;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.awt.Frame;
import java.io.*;
import java.net.ServerSocket;
import java.net.Socket;
import java.util.ArrayList;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.concurrent.atomic.AtomicReference;

import static java.lang.Thread.sleep;

public class Player{
    private final static int O = MyFrame.O;
    private final static int X = MyFrame.X;
    public final static int PLAYER1 = X;
    public final static int PLAYER2 = O;
    private final static int port = 5090;
    private Socket socket;
    private ServerSocket serverSocket;
    private InputStream inputStream;
    private OutputStream outputStream;
    private BufferedReader bufferedReader;
    private BufferedWriter bufferedWriter;
    private JFrame frame;
    private JPanel chessBoard;
    private String msg;
    private int state;
    private final static int INPUTNAME = 0;
    private final static int GAMETIME = 1;
    private final static int GAMEOVER = 2;
    private AtomicBoolean playerInputName;
    private AtomicBoolean  opponentInputName;
    private AtomicBoolean  playerWantRestart;
    private AtomicBoolean  opponentWantRestart;
    public int playerNumber;
    public int nowTurn;

    public void playerHaveSetName(){
        System.out.println("Player have set name");
        this.playerInputName.set(true);
        sendMessage("Player have set Name.");
    }

    private void opponentHaveSetName(){
        System.out.println("Opponent have Set Name");
        this.opponentInputName.set(true);
    }

    private void opponentExitGame(){
        state = GAMEOVER;
        MyDialog.opponentExit(frame, this);
    }

    public void startGame() {
        state = GAMETIME;
        playerWantRestart.set(false);
        opponentWantRestart.set(false);
        System.out.println("Player" + playerNumber + " Starting game...");
        nowTurn = PLAYER1;
        if(playerNumber == PLAYER1){
            playerTurn();
        }
        else{
            opponentTurn();
        }
    }

    public void playerRestartGame(){
        playerWantRestart.set(true);
        sendMessage("Restart");
    }

    public void opponentRestartGame(){
        opponentWantRestart.set(true);
    }

    public void playerExitGame(){
        try{
            sendMessage("Exit");
        }catch(Exception e){
            e.printStackTrace();
        }
        frame.dispose();
        closeConnections();
    }

    public void gameOver(){
        state = GAMEOVER;
        waitForAllWantRestartThread();
    }

    private void playerTurn(){
        nowTurn = playerNumber;
        System.out.println("Player" + playerNumber + ", Who's turn: " + nowTurn);
        ((ChessBoard)chessBoard).allCanPress();
    }

    private void opponentTurn(){
        nowTurn = (playerNumber == PLAYER1) ? PLAYER2 : PLAYER1;
        System.out.println("Player" + playerNumber + ", Who's turn: " + nowTurn);
        ((ChessBoard)chessBoard).allCantPress();
    }

    public void playerPress(int[] coordinate){
        sendMessage("" + coordinate[0] + coordinate[1]);
        opponentTurn();
    }

    private void opponentPress(int[] coordinate){
        ((ChessBoard) chessBoard).pressAt(coordinate);
        playerTurn();
    }

    private void sendMessage(String message){
        try {
            bufferedWriter.write(message);
            bufferedWriter.newLine();
            bufferedWriter.flush();
        }catch (IOException e){
            throw new RuntimeException(e);
        }
    }

    private void receiveMessageThread(){
        new Thread(()->{
            try {
                while(true){
                    sleep(100);
                    msg = bufferedReader.readLine();
                    System.out.println("Player" + playerNumber + " receive the message: \"" + msg + "\"");
                    if(msg == null){
                        continue;
                    }
                    else if(msg.equals("Player have set Name.")){
                        opponentHaveSetName();
                    }
                    else if(msg.equals("Exit")){
                        opponentExitGame();
                    }
                    else if(msg.equals("Restart")){
                        opponentRestartGame();
                    }
                    else if(
                            msg.charAt(0) - '0' >= 0
                            && msg.charAt(0) - '0' < 3
                            && msg.charAt(1) - '0' >= 0
                            && msg.charAt(1) - '0' < 3
                            && state == GAMETIME){
                        opponentPress(new int[]{msg.charAt(0) - '0', msg.charAt(1) - '0'});
                    }
                    else{
                        System.out.println("Invalid Input: " + msg);
                    }
                }
            }catch (IOException e){
                throw new RuntimeException(e);
            } catch (InterruptedException e) {
                throw new RuntimeException(e);
            }
        }).start();
        }

    private void waitForAllInputNameThread(){
        new Thread(()->{
            while(!(playerInputName.get() && opponentInputName.get())){
                try {
                    sleep(100);
                } catch (InterruptedException e) {
                    throw new RuntimeException(e);
                }
            }
            startGame();
        }).start();
    }

    private void waitForAllWantRestartThread(){
        new Thread(()->{
            while(!(playerWantRestart.get() && opponentWantRestart.get())){
                try {
                    sleep(100);
                } catch (InterruptedException e) {
                    throw new RuntimeException(e);
                }
            }
            startGame();
        }).start();
    }

    private void setup(){
        try {
            this.inputStream = socket.getInputStream();
            this.outputStream = socket.getOutputStream();
            bufferedReader = new BufferedReader(new InputStreamReader(inputStream));
            bufferedWriter = new BufferedWriter(new OutputStreamWriter(outputStream));
            receiveMessageThread();
            waitForAllInputNameThread();
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
    }

    private void closeConnections(){
        try {
            if(socket != null) {
                socket.close();
            }
            if(serverSocket != null) {
                serverSocket.close();
            }
        }catch (IOException e){
            throw new RuntimeException(e);
        }
    }

    public Player(int playerNumber){
        this.playerNumber = playerNumber;
        this.playerInputName = new AtomicBoolean(false);
        this.opponentInputName = new AtomicBoolean(false);
        playerWantRestart = new AtomicBoolean(false);
        opponentWantRestart = new AtomicBoolean(false);
        this.msg = null;
        this.state = INPUTNAME;
        if(playerNumber == X) {
            try {
                this.serverSocket = new ServerSocket(port);
                new Thread(() -> {
                    try {
                        System.out.println("Waiting for connection from port " + port);
                        this.socket = serverSocket.accept();
                        setup();
                        System.out.println("Connected to port " + port);
                    } catch (Exception e) {
                        System.out.println("Error accepting connection");
                        throw new RuntimeException(e);
                    }
                    }).start();
                } catch (IOException e) {
                    throw new RuntimeException(e);
            }
        }
        else {
            new Thread(() -> {
                try {
                    sleep(1000);
                    System.out.println("Connected to address: \"127.0.0.1\", port: [" + port + "]");
                    this.socket = new Socket("127.0.0.1", port);
                    setup();
                    System.out.println("Connected to port " + port);
                } catch (Exception e) {
                    System.out.println("Error connecting to socket");
                    throw new RuntimeException(e);
                }
            }).start();
        }

        frame = new MyFrame(this);

        frame.setDefaultCloseOperation(JFrame.DISPOSE_ON_CLOSE);
        frame.addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosed(WindowEvent e) {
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
        chessBoard = ((MyFrame)frame).getChessBoard();
        ((ChessBoard)chessBoard).allCantPress();
    }
}
