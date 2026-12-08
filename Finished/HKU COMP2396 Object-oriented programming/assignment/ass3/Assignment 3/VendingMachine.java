import java.util.ArrayList;
public class VendingMachine {
    // ArrayList of Integers represents inserted coins in Coin Slot
    private ArrayList<Integer> insertedCoins;
    // ArrayList of Product represents inventories of products
    private ArrayList<Product> products;

    public VendingMachine() {
        insertedCoins = new ArrayList<Integer>();
        products = new ArrayList<Product>();
    }
    public void addProduct(Product p) {
        products.add(p);
    }

    public String addProduct(String name, int n){
        for(Product p : products){
            if(p.getName().equals(name)){
                p.add(n);
                return "Added " + name + " for " + Integer.toString(n) + " can(s).";
            }
        }
        return null;
    }

    public void insertCoin(Integer c) {
        insertedCoins.add(c);
    }

    public void initializeProducts() {
    /* Write some code here so that all the products are initialized with quantity
    0 with their corresponding price. Please refer to Notes 6 in page 5 for the
    products and their corresponding price.
    */
        products.add(new Product("Cocacola", 4, 0));
        products.add(new Product("Pepsi", 5, 0));
        products.add(new Product("Sprite", 6, 0));
        products.add(new Product("Mirinda", 7, 0));
        products.add(new Product("Gatorade", 8, 0));
        products.add(new Product("Bonaqua", 11, 0));
        products.add(new Product("RedBull", 12, 0));
        products.add(new Product("Tropicana", 15, 0));
        products.add(new Product("MinuteMaid", 10, 0));
    }
    /* You may add other properties and methods */

    public void sortCoins(){
        sortCoins(1);
    }

    private void sortCoins(int end){
        if(end >= insertedCoins.size())return;
        for(int i = end; i>0; i--){
            if(insertedCoins.get(i) >= insertedCoins.get(i-1)){
                int temp = insertedCoins.get(i-1);
                insertedCoins.set(i-1, insertedCoins.get(i));
                insertedCoins.set(i, temp);
            }
            else {
                sortCoins(end+1);
                return;
            }
        }
    }

    public int sumCoins() {
        int sum = 0;
        for (int i : insertedCoins) {
            sum += i;
        }
        return sum;
    }

    public String checkProduct(String name){
        for(Product p : products){
            if(p.getName().equals(name)){
                return p.check();
            }
        }
        return null;
    }

    public String listCoins(){
        String output = "";
        for(int i = 0; i < insertedCoins.size(); i++){
            output += (i==0 ? "$" : ", $") + Integer.toString(insertedCoins.get(i));
        }
        return output;
    }

    public String rejectCoins(){
        if(insertedCoins.isEmpty())return "Rejected no coin!";
        String output = "Rejected ";
        output += listCoins();
        output += ". $" + Integer.toString(sumCoins()) + " in total.";
        insertedCoins.clear();
        return output;
    }

    public String buy(String name){
        for(Product p : products){
            if(p.getName().equals(name)){
                if(sumCoins() < p.getPrice()){
                    return "Not enough credit to buy " + name + "! Inserted $" + Integer.toString(sumCoins()) + " but needs $" + Integer.toString(p.getPrice()) + ".";
                }
                else if(p.isEmpty()){
                    return name + " is out of stock!";
                }
                p.buyOne();
                int moneyRequire =  p.getPrice();
                int ptr = 0;
                int totalCoins = sumCoins();
                while(moneyRequire > 0){
                    if(moneyRequire < insertedCoins.get(ptr)){
                        if(ptr <insertedCoins.size()-1)ptr++;
                        else{
                            if(insertedCoins.get(ptr) == 10){
                                insertedCoins.remove(ptr);
                                insertedCoins.add(5);
                                insertedCoins.add(5);
                            }
                            else if(insertedCoins.get(ptr) == 5){
                                insertedCoins.remove(ptr);
                                insertedCoins.add(2);
                                insertedCoins.add(2);
                                insertedCoins.add(1);
                            }
                            else if(insertedCoins.get(ptr) == 2){
                                insertedCoins.remove(ptr);
                                insertedCoins.add(1);
                                insertedCoins.add(1);
                            }
                        }
                    }
                    else{
                        moneyRequire -= insertedCoins.get(ptr);
                        insertedCoins.remove(ptr);
                    }
                }
                String output = "Dropped " + name + ". Paid $" + Integer.toString(totalCoins) + (sumCoins() == 0 ? ". No change." : ". Your change: " + listCoins() + ".");
                rejectCoins();
                return output;
            }
        }
        return null;
    }
}