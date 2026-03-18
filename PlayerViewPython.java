package l3s6.projet.star.robot;

import l3s6.projet.star.interaction.view.PlayerView;
import java.net.URISyntaxException;
import java.io.IOException;

public class PlayerViewPython extends PlayerView {
    private IPythonCallback callback;

    public PlayerViewPython(String ip, int port, String id, IPythonCallback callback) throws URISyntaxException, InterruptedException{
        super(ip, port, id);
        this.callback = callback;
    }

    public void updateOnOffer(String id, Object player, String tile) {
        callback.updateOnOffer(id, player, tile);
    }

    public void updateOnPlace(String id, Object player, String tile,
                                String orientation, int x, int y) {
        callback.updateOnPlace(id, player, tile, orientation, x, y);
    }
}