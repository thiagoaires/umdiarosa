// Detecta rostos com o Vision do macOS e imprime "x y largura altura" (pixels, origem no canto superior esquerdo).
import AppKit
import Vision

let url = URL(fileURLWithPath: CommandLine.arguments[1])
guard let imagem = NSImage(contentsOf: url), let rep = imagem.representations.first else {
    FileHandle.standardError.write("não abri \(url.path)\n".data(using: .utf8)!)
    exit(1)
}
let largura = Double(rep.pixelsWide), altura = Double(rep.pixelsHigh)
let pedido = VNDetectFaceRectanglesRequest()
try VNImageRequestHandler(url: url).perform([pedido])
for rosto in pedido.results ?? [] {
    let b = rosto.boundingBox
    print(Int(b.minX * largura), Int((1 - b.maxY) * altura), Int(b.width * largura), Int(b.height * altura))
}
