public class Product {
    private String name;
    private int price;
    private int quantity;
    public Product(String name, int price, int quantity) {
        this.name = name;
        this.price = price;
        this.quantity = quantity;
    }
    /* You may add other properties and methods */

    public String check(){
        return name + ": Price = " + price + ", Quantity = " + quantity + ".";
    }

    public String getName(){
        return name;
    }

    public boolean isEmpty(){
        return quantity == 0;
    }
    public int getPrice(){
        return price;
    }

    public void buyOne(){
        quantity--;
    }

    public void add(int n){
        quantity += n;
    }
}