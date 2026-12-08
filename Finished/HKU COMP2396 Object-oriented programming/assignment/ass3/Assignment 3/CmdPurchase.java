public class CmdPurchase implements Command {

    @Override
    public String execute(VendingMachine v, String[] cmdParts) {
        String productName = cmdParts[1];
        return v.buy(productName);
    }
}
