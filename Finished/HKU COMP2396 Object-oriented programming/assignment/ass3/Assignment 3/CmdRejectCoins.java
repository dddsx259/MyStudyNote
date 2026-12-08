public class CmdRejectCoins implements Command {
    @Override
    public String execute(VendingMachine v, String[] cmdParts) {
        return v.rejectCoins();
    }
}
