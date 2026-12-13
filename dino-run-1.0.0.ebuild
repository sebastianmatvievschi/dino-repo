EAPI=8
DESCRIPTION="Offline terminal Chrome Dino runner game"
HOMEPAGE="https://localhost"
LICENSE="MIT"
SLOT="0"
KEYWORDS="~amd64 ~arm64 ~x86"
RDEPEND="dev-lang/python"
S="${WORKDIR}"
src_install() {
	dobin "${FILESDIR}/dino"
}
