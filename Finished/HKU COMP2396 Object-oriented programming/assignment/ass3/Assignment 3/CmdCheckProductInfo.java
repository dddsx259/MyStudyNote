public class CmdCheckProductInfo implements  Command{
    @Override
    public String execute(VendingMachine v, String[] cmdParts) {
        String productName = cmdParts[1];
        return v.checkProduct(productName);
    }
}
