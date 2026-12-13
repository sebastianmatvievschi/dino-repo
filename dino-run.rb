class DinoRun < Formula
  desc "Offline terminal Chrome Dino runner game"
  homepage "https://github.com"
  url "https://github.com"
  sha256 "6227f6776c024f5f2258d2448683780d677035e46079128674dd4acffd9acbdb"
  version "1.0.0"
  license "MIT"
  depends_on "python@3"

  def install
    bin.install "usr/bin/dino"
  end

  test do
    system "#{bin}/dino", "--distro"
  end
end
