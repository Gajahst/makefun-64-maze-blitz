import os
from heapq import heappush, heappop

T01 = bytes.maketrans(b'.SE#\n', b'11100')
TB = bytes.maketrans(b'.SE#\n', b'\x01\x01\x01\x00\x00')


def bits(W, U, sb, eb):
    # layer-by-layer BFS on a bitboard: one bit per cell, rows W = C+1 wide
    # (the newline column is a wall, so rows never run together)
    f = 1 << sb
    U ^= f
    e = 1 << eb
    d = 0
    while f:
        d += 1
        f = (f << 1 | f >> 1 | f << W | f >> W) & U
        if f & e:
            return d
        U ^= f
    return -1


def jump(W, blk):
    # Dijkstra over junction cells; straight 1-wide corridor runs are
    # skipped in one find() call with their length as the edge weight
    o = b'\x00' * W + blk.translate(TB) + b'\x00' * W
    n = len(o)
    s = blk.find(b'S') + W
    e = blk.find(b'E') + W
    a = int.from_bytes(o)
    up = int.from_bytes(o[W:] + b'\x00' * W)
    dn = int.from_bytes(b'\x00' * W + o[:-W])
    lf = int.from_bytes(o[1:] + b'\x00')
    rt = int.from_bytes(b'\x00' + o[:-1])
    hb = bytearray((a & ~(up | dn)).to_bytes(n))
    vb = bytearray((a & ~(lf | rt)).to_bytes(n))
    hb[s] = hb[e] = vb[s] = vb[e] = 0
    hf = bytes(hb)
    vcols = [bytes(vb[c::W]) for c in range(W)]
    dist = [1 << 30] * n
    dist[s] = 0
    h = [s]
    while h:
        x = heappop(h)
        d = x >> 15
        p = x & 32767
        if d > dist[p]:
            continue
        if p == e:
            return d
        d1 = d + 1
        q = p + 1
        if o[q]:
            if hf[q]:
                q = hf.find(0, q)
                if o[q]:
                    nd = d + q - p
                    if nd < dist[q]:
                        dist[q] = nd
                        heappush(h, nd << 15 | q)
            elif d1 < dist[q]:
                dist[q] = d1
                heappush(h, d1 << 15 | q)
        q = p - 1
        if o[q]:
            if hf[q]:
                q = hf.rfind(0, 0, q)
                if o[q]:
                    nd = d + p - q
                    if nd < dist[q]:
                        dist[q] = nd
                        heappush(h, nd << 15 | q)
            elif d1 < dist[q]:
                dist[q] = d1
                heappush(h, d1 << 15 | q)
        q = p + W
        if o[q]:
            if vb[q]:
                c = p % W
                q = vcols[c].find(0, q // W) * W + c
                if o[q]:
                    nd = d + (q - p) // W
                    if nd < dist[q]:
                        dist[q] = nd
                        heappush(h, nd << 15 | q)
            elif d1 < dist[q]:
                dist[q] = d1
                heappush(h, d1 << 15 | q)
        q = p - W
        if o[q]:
            if vb[q]:
                c = p % W
                q = vcols[c].rfind(0, 0, q // W) * W + c
                if o[q]:
                    nd = d + (p - q) // W
                    if nd < dist[q]:
                        dist[q] = nd
                        heappush(h, nd << 15 | q)
            elif d1 < dist[q]:
                dist[q] = d1
                heappush(h, d1 << 15 | q)
    return -1


def solve(data):
    nl = data.index(b'\n')
    t = int(data[:nl])
    pos = nl + 1
    out = []
    for _ in range(t):
        nl = data.index(b'\n', pos)
        sp = data.index(b' ', pos)
        R = int(data[pos:sp])
        W = int(data[sp + 1:nl]) + 1
        pos = nl + 1
        end = pos + R * W
        blk = data[pos:end]
        pos = end
        L = R * W - 1
        sb = L - blk.find(b'S')
        eb = L - blk.find(b'E')
        if eb < sb:
            sb, eb = eb, sb
        U = int(blk.translate(T01), 2)
        corr = (U & ~(U << W | U >> W)) | (U & ~(U << 1 | U >> 1))
        if (U.bit_count() - corr.bit_count()) * 100 < 31 * U.bit_count():
            out.append(jump(W, blk))
        else:
            out.append(bits(W, U, sb, eb))
    return out


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as fh:
        data = fh.read()
    out = solve(data)
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as fh:
        fh.write('\n'.join(map(str, out)) + '\n')


main()
