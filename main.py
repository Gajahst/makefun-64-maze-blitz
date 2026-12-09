import os
from _heapq import heappush, heappop

T01 = bytes.maketrans(b'.SE#\n', b'11100')
TB = bytes.maketrans(b'.SE#\n', b'\x01\x01\x01\x00\x00')
T10 = bytes.maketrans(b'01', b'\x00\x01')


def bits(W, U, sb, eb):
    # Bidirectional layer-by-layer BFS on a bitboard: one bit per cell, rows
    # W = C+1 bits wide (the newline column is a wall, so rows never run
    # together and nothing wraps). a grows from one end, b from the other;
    # U holds the open cells neither side has reached. When a's raw
    # neighbourhood touches b's frontier the two searches meet: d steps.
    a = 1 << sb
    b = 1 << eb
    U ^= a | b
    d = 1
    while True:
        x = a << 1 | a >> 1 | a << W | a >> W
        if x & b:
            return d
        a = x & U
        if not a:
            return -1
        U ^= a
        d += 1
        x = b << 1 | b >> 1 | b << W | b >> W
        if x & a:
            return d
        b = x & U
        if not b:
            return -1
        U ^= b
        d += 1


def jump(W, blk, hv, vv, n):
    # Dijkstra over junction cells; straight 1-wide corridor runs are
    # skipped in one find() call with their length as the edge weight.
    # hv / vv: bitboards of horizontal / vertical corridor cells (S, E cleared).
    z = b'\x00' * W
    o = z + blk.translate(TB) + z
    s = blk.find(b'S') + W
    e = blk.find(b'E') + W
    hf = z + format(hv, '0%db' % n).encode().translate(T10) + z
    vb = z + format(vv, '0%db' % n).encode().translate(T10) + z
    vcols = [vb[c::W] for c in range(W)]
    n += W + W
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
        hv = U & ~(U << W | U >> W)
        vv = U & ~(U << 1 | U >> 1)
        # mostly corridors (fewer than 31% junction cells): skip runs
        if (U.bit_count() - (hv | vv).bit_count()) * 100 < 31 * U.bit_count():
            m = ~(1 << sb | 1 << eb)
            out.append(jump(W, blk, hv & m, vv & m, L + 1))
        else:
            out.append(bits(W, U, sb, eb))
    return out


def main():
    # the grader mounts the test at /input and collects /output; the kit's
    # local process driver passes the same folders in these variables
    env = os.environ
    idir = env.get('MAKEFUN_INPUT_DIR', '/input')
    odir = env.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(idir)[0]
    with open(idir + '/' + name, 'rb') as fh:
        data = fh.read()
    out = solve(data)
    os.makedirs(odir, exist_ok=True)
    with open(odir + '/' + name[:-3] + '.out', 'w') as fh:
        fh.write('\n'.join(map(str, out)) + '\n')


main()
