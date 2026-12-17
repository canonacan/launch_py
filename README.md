
# ROS 2 İki Kaplumbağa Launch Uygulaması

## 1. Proje Hakkında

Bu proje, ROS 2 Humble kullanılarak Python programlama dili ile geliştirilmiştir.

Projede iki ayrı Turtlesim simülatörü aynı anda çalıştırılmaktadır. Her simülatörde bulunan kaplumbağa, kendisine ait hareket düğümü tarafından bağımsız olarak dairesel hareket ettirilmektedir.

Kaplumbağalar `kt1` ve `kt2` namespace değerleri kullanılarak birbirinden ayrılmıştır. Hareket hızları launch dosyasına komut satırından argüman olarak aktarılabilmektedir.

Ayrıca bonus kapsamında parametreler YAML dosyasından okunabilmektedir.

## 2. Kullanılan Teknolojiler

- Ubuntu 22.04
- ROS 2 Humble
- Python 3
- Turtlesim
- rclpy
- geometry_msgs
- ROS 2 Launch System
- YAML

## 3. Proje Özellikleri

- İki ayrı Turtlesim simülatörünün aynı anda çalıştırılması.
- `kt1` ve `kt2` namespace kullanımı.
- İki bağımsız `daire_param` düğümü.
- Kaplumbağaların birbirinden bağımsız hareket etmesi.
- `hiz1` ve `hiz2` launch argümanları ile hız kontrolü.
- YAML dosyasından parametre okuma.
- ROS 2 node ve topic bağlantılarının RQT Graph ile görüntülenmesi.

## 4. Proje Dosya Yapısı

```text
launch_py/
├── launch_py/
│   ├── __init__.py
│   └── daire_param.py
├── launch/
│   ├── iki_kaplumbaga.launch.py
│   └── iki_kaplumbaga_yaml.launch.py
├── config/
│   └── iki_kaplumbaga.yaml
├── ekran_goruntuleri/
├── resource/
│   └── launch_py
├── package.xml
├── setup.py
├── setup.cfg
├── .gitignore
└── README.md
```

## 5. Kurulum

### Gereksinimler

ROS 2 Humble kurulu Ubuntu 22.04 işletim sistemi gereklidir.

Öncelikle ROS 2 ortamını etkinleştirin:

```bash
source /opt/ros/humble/setup.bash
```

Gerekli paketleri yükleyin:

```bash
sudo apt update
sudo apt install ros-humble-turtlesim ros-humble-rqt-graph
```

### Projeyi İndirme

Çalışma alanını oluşturun:

```bash
mkdir -p ~/robotik/ros2_ws/src
cd ~/robotik/ros2_ws/src
```

GitHub deposunu klonlayın:

```bash
git clone https://github.com/canonacan/launch_py.git
```

### Derleme

Çalışma alanına geçin:

```bash
cd ~/robotik/ros2_ws
```

ROS 2 ortamını etkinleştirin:

```bash
source /opt/ros/humble/setup.bash
```

Paketi derleyin:

```bash
colcon build --packages-select launch_py
```

Derleme tamamlandıktan sonra:

```bash
source install/setup.bash
```

## 6. Uygulamanın Çalıştırılması

### 6.1. Komut Satırından Hız Parametreleri Verme

İki kaplumbağayı farklı hızlarla çalıştırmak için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.0 hiz2:=4.0
```

Burada:

- `hiz1`: Birinci kaplumbağanın doğrusal hareket hızıdır.
- `hiz2`: İkinci kaplumbağanın doğrusal hareket hızıdır.

Varsayılan değerlerle çalıştırmak için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

### 6.2. YAML Dosyasından Parametre Okuma (Bonus)

Parametreleri YAML dosyasından okumak için:

```bash
ros2 launch launch_py iki_kaplumbaga_yaml.launch.py
```

Kullanılan parametre dosyası:

```text
config/iki_kaplumbaga.yaml
```

Bu dosya üzerinden iki kaplumbağanın hareket parametreleri ayrı ayrı belirlenmektedir.

## 7. ROS 2 Kontrol Komutları

Çalışan düğümleri görüntülemek için:

```bash
ros2 node list
```

Topic listesini görüntülemek için:

```bash
ros2 topic list
```

Birinci kaplumbağanın hız parametresini kontrol etmek için:

```bash
ros2 param get /kt1/daire_param linear_x
```

İkinci kaplumbağanın hız parametresini kontrol etmek için:

```bash
ros2 param get /kt2/daire_param linear_x
```

ROS 2 düğüm ve topic bağlantı grafiğini görüntülemek için:

```bash
rqt_graph
```

## 8. Ekran Görüntüleri

Uygulamanın çalışmasına ve ROS 2 düğüm bağlantılarına ait ekran görüntüleri `ekran_goruntuleri/` klasöründe bulunmaktadır.

Bu klasörde:
- Turtlesim simülasyon görüntüleri
- ROS 2 düğüm ve topic bağlantı grafiği
- Uygulama testlerine ait görüntüler

yer almaktadır.

## 9. Geliştirici

**Muhammed Can Önaçan**

Konya Teknik Üniversitesi  
Yazılım Mühendisliği

## 10. Lisans

Apache-2.0
