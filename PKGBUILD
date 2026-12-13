# Maintainer: Sebastian Matvievschi <sebastianmatvievschi@https://github.com>
pkgname=dino-run
pkgver=1.0.0
pkgrel=1
pkgdesc="Offline terminal Chrome Dino runner game built in Python curses"
arch=('any')
url="https://https://github.comsebastianmatvievschi/dino-repo"
license=('MIT')
depends=('python')
source=("dino.py::https://https://githubusercontent.comsebastianmatvievschi/dino-repo/main/dino.py"
        "LICENSE::https://https://githubusercontent.comsebastianmatvievschi/dino-repo/main/LICENSE")
sha256sums=('9f9eb4fb669aaba66265c23ec16aa79eea807f2df37630ed8c08729a058ed8c9'
            'SKIP')

package() {
    install -Dm755 "${srcdir}/dino.py" "${pkgdir}/usr/bin/dino"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
