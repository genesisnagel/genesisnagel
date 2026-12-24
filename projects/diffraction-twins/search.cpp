// c++ -std=c++17 -O3 search.cpp -o search && ./search
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
using Mask = std::uint32_t;
constexpr Mask left = 1u | 1u<<5 | 1u<<10 | 1u<<15 | 1u<<20;

bool connected(Mask m) {
    Mask seen = m & -m;
    for (;;) {
        Mask next = seen | (m & ((seen << 5) | (seen >> 5) |
                    ((seen & ~left) >> 1) | ((seen & ~(left << 4)) << 1)));
        if (next == seen) return seen == m;
        seen = next;
    }
}

// Index by 9*dy+dx. Row-major point order picks the positive half.
// The reverse counts mirror these and the origin count equals size.
std::string key(Mask m) {
    int coords[25], n = 0;
    std::string bins(40, 0);
    for (int i = 0; m; ++i, m >>= 1) if (m & 1) {
        int v = 9*(i/5) + i%5;
        for (int j = 0; j < n; ++j) ++bins[v-coords[j]-1];
        coords[n++] = v;
    }
    return bins;
}

template<class Visit>
void subsets(int remaining, int start, Mask prefix, Visit& visit) {
    if (!remaining) { visit(prefix); return; }
    for (int i = start; i <= 25-remaining; ++i)
        subsets(remaining-1,i+1,prefix | (1u<<i),visit);
}

int main(int argc, char**) {
    if (argc > 1) std::cerr << "const twins = [\n";
    int expected = 1;
    std::cout << "size total connected mixed_keys example_masks\n";
    for (int k=1; k<=25; ++k) {
        expected = expected*(26-k)/k;
        std::unordered_map<std::string, Mask> whole;
        int total=0, joined=0, mixed=0;
        Mask a=0,b=0;
        auto first = [&](Mask m) {
            ++total;
            if (connected(m)) { ++joined; whole.emplace(key(m),m); }
        };
        subsets(k,0,0,first);
        if (total != expected) throw std::logic_error("subset count");
        auto second = [&](Mask m) {
            if (connected(m)) return;
            auto it = whole.find(key(m));
            if (it == whole.end()) return;
            if (!mixed) { a=it->second; b=m; }
            if (argc > 1) std::cerr << "  [" << k << "," << it->second << "," << m << "],\n";
            ++mixed;
            whole.erase(it); // count each shared signature just once
        };
        subsets(k,0,0,second);
        std::cout << k << ' ' << total << ' ' << joined << ' ' << mixed;
        if (mixed) std::cout << ' ' << a << ' ' << b;
        std::cout << std::endl;
    }
    if (argc > 1) std::cerr << "];\n";
}
