public class CmdAddProduct implements Command{
    @Override
    public String execute(VendingMachine v, String[] cmdParts) {
        String name = cmdParts[1];
        int n = Integer.valueOf(cmdParts[2]);
        return v.addProduct(name,n);
    }
}
