# Maintainer: Sebastian Matvievschi <sebastianmatvievschi@https://github.com/raw/main/LICENSE/raw/main/dino.py>
pkgname=dino-run
pkgver=1.0.0
pkgrel=1
pkgdesc="Offline terminal Chrome Dino runner game built in Python curses"
arch=('any')
url="https://github.com/raw/main/LICENSE/raw/main/dino.py"
license=('MIT')
depends=('python')
source=("dino.py::https://github.com/raw/main/LICENSE/raw/main/dino.py/dino.py"
        "LICENSE::https://github.com/raw/main/LICENSE/raw/main/dino.py/LICENSE")
sha256sums=('9f9eb4fb669aaba66265c23ec16aa79eea807f2df37630ed8c08729a058ed8c9'
            'SKIP')

package() {
    install -Dm755 "${srcdir}/dino.py" "${pkgdir}/usr/bin/dino"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
