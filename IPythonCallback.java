package l3s6.projet.star.robot;

public interface IPythonCallback {
    void updateOnOffer(String id, String player, String tile);
    void updateOnPlace(String id, String player, String orientation, int x, int y);
}