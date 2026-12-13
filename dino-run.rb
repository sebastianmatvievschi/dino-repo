class DinoRun < Formula
  desc "Offline terminal Chrome Dino runner game"
  homepage "https://github.com"
  url "https://github.com/dino-run-1.0.0-linux-universal.tar.gz"
  version "1.0.0"
  license "MIT"
  depends_on "python@3"

  def install
    bin.install "usr/bin/dino"
  end
end
