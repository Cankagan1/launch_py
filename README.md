# launch_py - İki Kaplumbağa Launch Dosyası

Bu ROS 2 paketi, `turtlesim_node` simülatörünü `kt1` ve `kt2` namespace'leriyle iki kez başlatır ve her iki kaplumbağayı `daire_param` düğümü ile farklı hızlarda hareket ettirir. Parametreler **Bonus** kapsamında `config/params.yaml` dosyasından okunmaktadır.

## Dosya Yapısı
- `launch/iki_kaplumbaga.launch.py`: İki simülatör ve hareket düğümlerini başlatan launch dosyası
- `config/params.yaml`: `kt1` ve `kt2` için doğrusal (`linear_x`) ve açısal (`angular_z`) hız parametreleri
- `launch_py/daire_param.py`: Kaplumbağalara hız komutu (`turtle1/cmd_vel`) yayınlayan düğüm
- `rqt_graph.png`: Çalışan düğümler ve topic bağlantıları ekran görüntüsü

## Derleme
```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
