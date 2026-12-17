
# ROS 2 İki Kaplumbağa Launch Uygulaması

## Proje Hakkında

Bu proje, ROS 2 Humble kullanılarak Python ile geliştirilmiştir.

Uygulamada iki ayrı Turtlesim simülatörü çalıştırılmakta ve her simülatörde bulunan kaplumbağa bağımsız olarak dairesel hareket etmektedir.

İki kaplumbağa farklı namespace değerleri altında çalıştırılarak birbirinden ayrılmıştır. Hareket hızları launch dosyasına komut satırından parametre olarak aktarılabilmektedir.

## Kullanılan Teknolojiler

- Ubuntu 22.04
- ROS 2 Humble
- Python 3
- Turtlesim
- rclpy
- Launch System
- YAML

## Proje Özellikleri

- İki ayrı Turtlesim simülatörü.
- `kt1` ve `kt2` namespace kullanımı.
- İki bağımsız `daire_param` düğümü.
- Komut satırından hız parametresi aktarımı.
- YAML dosyasından parametre okuma.
- ROS 2 düğüm ve topic bağlantılarının RQT Graph ile görüntülenmesi.

## Kurulum

ROS 2 Humble kurulu bir Ubuntu 22.04 sisteminde terminal açın.

ROS 2 ortamını etkinleştirin:

```bash
source /opt/ros/humble/setup.bash
```

Gerekli paketleri kurun:

```bash
sudo apt update
sudo apt install ros-humble-turtlesim ros-humble-rqt-graph
```

Çalışma alanını oluşturun:

```bash
mkdir -p ~/robotik/ros2_ws/src
cd ~/robotik/ros2_ws/src
```

Projeyi GitHub üzerinden indirin:

```bash
git clone https://github.com/canonacan/launch_py.git
```

Çalışma alanına dönün ve derleyin:

```bash
cd ~/robotik/ros2_ws

source /opt/ros/humble/setup.bash

colcon build --packages-select launch_py
```

Derleme sonrasında:

```bash
source install/setup.bash
```

## Çalıştırma

İki kaplumbağayı farklı hızlarla başlatmak için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.0 hiz2:=4.0
```

Burada:

- `hiz1`: Birinci kaplumbağanın doğrusal hareket hızı.
- `hiz2`: İkinci kaplumbağanın doğrusal hareket hızı.

Varsayılan değerlerle çalıştırmak için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

## YAML ile Parametre Kullanımı

Parametreleri YAML dosyasından okumak için:

```bash
ros2 launch launch_py iki_kaplumbaga_yaml.launch.py
```

Parametre dosyası:

```text
config/iki_kaplumbaga.yaml
```

## ROS 2 Kontrol Komutları

Çalışan düğümleri görüntülemek için:

```bash
ros2 node list
```

Topic listesini görüntülemek için:

```bash
ros2 topic list
```

Parametreleri kontrol etmek için:

```bash
ros2 param get /kt1/daire_param linear_x
ros2 param get /kt2/daire_param linear_x
```

ROS 2 düğüm grafiğini açmak için:

```bash
rqt_graph
```

## Proje Dosya Yapısı

```text
launch_py/
├── launch_py/
│   ├── __init__.py
│   └── daire_param.py
├── launch/
│   ├── iki_kaplumbaga.launch.py
│   ├── iki_kaplumbaga_yaml.launch.py
│   └── diğer launch örnekleri
├── config/
│   ├── params.yaml
│   └── iki_kaplumbaga.yaml
├── ekran_goruntuleri/
├── resource/
├── package.xml
├── setup.py
├── setup.cfg
├── .gitignore
└── README.md
```

## Geliştirici

Muhammed Can Önaçan

Konya Teknik Üniversitesi  
Yazılım Mühendisliği

## Lisans

Apache-2.0
