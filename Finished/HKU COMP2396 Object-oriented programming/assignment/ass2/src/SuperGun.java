/**
 * A weapon that provides a boost feature {@link #boost()}, can temporarily make double damage when boosted.
 *
 * @author dddsx259
 */
public class SuperGun extends Weapon{
    private boolean isBoost;

    /**
     * Constructs a super gun with name and the initial power.
     * @param name the name of the super gun.
     * @param power the power of the super gun.
     */
    public SuperGun(String name, int power){
        super(name,power);
        isBoost = false;
    }

    /**
     * Boost, and the next shoot will make double damage.
     */
    public void boost(){
        isBoost = true;
    }

    /**
     * Overrides {@link Weapon#shoot()} to return 2 damage after boost.
     * @return the power that the super gun shoots.
     */
    @Override
    public int shoot(){
        if(isBoost){
            isBoost = false;
            return 2 * super.shoot();
        }
        return super.shoot();
    }
}
