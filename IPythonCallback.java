package l3s6.projet.star.robot;

public interface IPythonCallback {
    void updateOnOffer(String id, Object player, String tile);
    void updateOnPlace(String id, Object player, String tile,
                        String orientation, int x, int y);
}