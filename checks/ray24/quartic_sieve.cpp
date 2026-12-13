// First-pair obstruction for C4 + C2 + X*C1 + C0. See Section 3 of a2-ray24.md.
// Compile without -DNDEBUG. OpenMP is optional.
#ifdef NDEBUG
#error "This certificate requires assertions"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <initializer_list>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using I = int64_t;
using Form = array<int, 11>; // k^4 ... z^4, k^2 ... z^2, Xk,Xz,1
I mod(I x, I p) { return (x % p + p) % p; }
I power(I a, int n, int p) {
  I b = 1;
  for (; n; n >>= 1, a = a * a % p)
    if (n & 1)
      b = b * a % p;
  return b;
}
// Interval Horner on [x/1000,(x+5)/1000], scaled by 1000^i.
bool arc(const Form &c) {
  for (int x = 5390; x < 5490; x += 5) {
    I lo = c[0], hi = c[0], d = 1;
    for (int i = 1; i <= 4; i++) {
      d *= 1000;
      lo = lo * (lo < 0 ? x + 5 : x) + c[i] * d;
      hi = hi * (hi < 0 ? x : x + 5) + c[i] * d;
    }
    if (lo <= d / 10000 && hi >= -d / 10000)
      return true;
  }
  return false;
}
// For u=k/z, h=X/z, t=z^2 mod p, cache all rows testing
// t^2 C4(u,1) + t C2(u,1) + t h C1(u,1) + C0.
struct Plane {
  int p;
  vector<array<int, 10>> points; // linear evaluation, constant omitted
  Plane(int p, int e) : p(p) {
    int t = power(100, e, p);
    vector<int> sq(p, -1);
    for (int x = 0; x < p; x++)
      sq[x * x % p] = x;
    for (I u = 0; u < p; u++) {
      if (!u && p % 4 == 3)
        continue;
      I Q = mod(65975 * u * u + 372000 * u - 2214144, p);
      int v = sq[mod(Q * t * power(100, p - 2, p) - 31 * u * u, p)];
      if (v < 0)
        continue;
      for (int h : {v, -v}) {
        if (p == 31 && mod(h - u * power(10, e, p), p))
          continue;
        array<int, 10> pt;
        pt[4] = t;
        pt[7] = 1;
        pt[9] = mod(h, p);
        for (int j : {3, 2, 1, 0, 6, 5, 8})
          pt[j] = u * pt[j + 1] % p;
        for (auto &a : pt)
          a = a * t % p;
        points.push_back(pt);
        if (v == 0)
          break;
      }
    }
  }
  bool test(const Form &c) const {
    for (auto &pt : points) {
      int sum = c[10];
      for (int j = 0; j < 10; j++)
        sum += pt[j] * c[j];
      if (sum % p == 0)
        return true;
    }
    return false;
  }
};

// Above the cached range, eliminate h using A(u)+h*B(u)=0.
// If B vanishes, the square test is still necessary.
bool direct(const Form &c, int e, int p) {
  I t = power(100, e, p), inv = power(t, p - 2, p),
    scale = t * power(100, p - 2, p) % p;
  I a[5];
  for (int i = 0; i < 5; i++)
    a[i] = mod(
        t * c[4 - i] + (i < 3 ? c[7 - i] : 0) + (i == 0 ? inv * c[10] : 0), p);
  for (I u = p % 4 == 3 ? 1 : 0; u < p; u++) {
    I A = a[4];
    for (int i = 3; i >= 0; i--)
      A = (A * u + a[i]) % p;
    I B = mod(c[8] * u + c[9], p);
    I q =
        mod(scale * mod((65975 * u + 372000) * u - 2214144, p) - 31 * u * u, p);
    if ((A * A - q * B * B) % p == 0 && (B || power(q, p / 2, p) != p - 1))
      return true;
  }
  return false;
}
struct Stage {
  int period;
  vector<vector<Plane>> cached;
  vector<int> extra;
  Stage(int m, initializer_list<int> primes) : period(m) {
    for (int p : primes) {
      assert(3 <= p && p < 5000 && p != 5 && power(100, m, p) == 1);
      for (int i = 2; i * i <= p; i++)
        assert(p % i != 0);
      if (p > 631 || m > 1260) {
        extra.push_back(p);
        continue;
      }
      int d = 1;
      while (power(100, d, p) != 1)
        d++;
      assert(m % d == 0 && (p != 31 || power(10, d, p) == 1));
      vector<Plane> ps;
      for (int j = 0; j < d; j++)
        ps.emplace_back(p, j);
      cached.push_back(move(ps));
    }
  }
  bool test(const Form &c, int e) const {
    for (auto &f : cached)
      if (!f[e % f.size()].test(c))
        return false;
    for (int p : extra)
      if (!direct(c, e, p))
        return false;
    return true;
  }
};
const vector<Stage> stages = {
    {1, {3, 11}},
    {3, {7, 13, 37}},
    {30, {31, 41, 61, 101, 211, 241, 271}},
    {180, {19, 73, 137, 181}},
    {1260,
     {29, 43, 71, 127, 239, 281, 421, 631, 1009, 1933, 2161, 2521, 2689, 3169,
      3541, 4649}},
    {2520, {17, 113, 337, 3361}},
    {27720,
     {23, 67, 89, 199, 331, 397, 463, 617, 661, 881, 991, 1321, 2311, 2377,
      3697, 3851, 4093, 4159, 4621}},
    {360360,
     {53,   79,   131,  157,  313,  521,  547,  859,  911,  937,  1093,
      1171, 1249, 1873, 1951, 2003, 2081, 2341, 2731, 2861, 3121, 3433}},
};
// At 2 and 5 use w=k^2 and s=X/k. Complete the table for the entire
// coefficient box, independently of the later enumeration order.
bool roots[2][33][65][65][65];
void local(int idx, int p, int m) {
  vector<int> squares;
  for (int k = 1; k < m; k++)
    if (k % p)
      squares.push_back(k * k % m);
  sort(squares.begin(), squares.end());
  squares.erase(unique(squares.begin(), squares.end()), squares.end());
  for (int s = 0; s < m; s++)
    if ((s * s + 31) % m == 0)
      for (int a = 1; a <= 32; a++)
        for (int b = -32; b <= 32; b++)
          for (int c = -32; c <= 32; c++)
            for (I w : squares) {
              int d = mod(-a * w * w - (b + c * s) * w, m);
              if (d > m / 2)
                d -= m;
              if (abs(d) <= 32)
                roots[idx][a][32 + b][32 + c][32 + d] = true;
            }
}
using Counts = array<I, 10>; // arc, local and eight periods
void test(const Form &c, Counts &counts, int i = 0, int e = 0, int period = 1) {
  if (i == (int)stages.size()) {
#pragma omp critical
    {
      for (int a : c)
        cout << a << " ";
      cout << e << "\n";
    }
    return;
  }
  auto &st = stages[i];
  assert(st.period % period == 0);
  for (int j = e; j < st.period; j += period)
    if (st.test(c, j)) {
      counts[i + 2]++;
      test(c, counts, i + 1, j, st.period);
    }
}
void search(Form &c, Counts &counts, int i, int left, int limit) {
  if (i == 10 && !c[8] && !c[9])
    return;
  if (i == 11) {
    counts[0]++;
    for (auto &r : roots)
      if (!r[c[0]][32 + c[5]][32 + c[8]][32 + c[10]])
        return;
    counts[1]++;
    test(c, counts);
    return;
  }
  int top = min(left, limit);
  for (int x = -top; x <= top; x++) {
    if (i == 10 && !x)
      continue;
    c[i] = x;
    search(c, counts, i + 1, left - abs(x), limit);
  }
}
struct Lead {
  Form c;
  int left;
};
void quartics(Form &c, int i, int left, int limit, vector<Lead> &tasks) {
  if (i == 5) {
    if (arc(c))
      tasks.push_back({c, left});
    return;
  }
  int top = min(left - 2, limit);
  for (int x = i ? -top : 1; x <= top; x++) {
    c[i] = x;
    quartics(c, i + 1, left - abs(x), limit, tasks);
  }
}
bool verify(int limit, int budget) {
  assert(limit >= 1 && limit <= 32 && budget >= 2 && budget <= 11 * limit);
  Form c{};
  vector<Lead> tasks;
  quartics(c, 0, budget, limit, tasks);
  vector<Counts> results(tasks.size());
#pragma omp parallel for schedule(dynamic)
  for (int j = 0; j < (int)tasks.size(); j++)
    search(tasks[j].c, results[j], 5, tasks[j].left, limit);
  Counts total{};
  for (auto &r : results)
    for (int i = 0; i < (int)total.size(); i++)
      total[i] += r[i];
  cerr << "limit=" << limit << " budget=" << budget
       << " leading=" << tasks.size() << " counts:";
  for (auto v : total)
    cerr << " " << v;
  cerr << "\n";
  return total[0] > 0 && !total.back();
}
// Cross-check both implementations of the same finite-field condition on
// sample forms, including vanishing linear coefficients. At 31 the cached
// test additionally enforces the sign fixed by the numerator equation.
void audit() {
  assert(stages.size() + 2 == Counts{}.size());
  for (const auto &stage : stages) {
    for (const auto &family : stage.cached) {
      for (int e = 0; e < (int)family.size(); e++) {
        const auto &f = family[e];
        for (int i = 0; i < 25; i++) {
          Form c{};
          for (int j = 0; j < 11; j++)
            c[j] = (i * i * 17 + j * j * 7 + i * j + e * 13) % 65 - 32;
          if (i % 4 == 0)
            c[8] = c[9] = 0;
          bool pass = direct(c, e, f.p);
          assert(f.p == 31 ? (!f.test(c) || pass) : f.test(c) == pass);
        }
      }
    }
    for (int p : stage.extra) {
      for (int e : {0, 1, stage.period - 1}) {
        Plane f(p, e);
        for (int i = 0; i < 25; i++) {
          Form c{};
          for (int j = 0; j < 11; j++)
            c[j] = (i * i * 17 + j * j * 7 + i * j + e * 13) % 65 - 32;
          if (i % 4 == 0)
            c[8] = c[9] = 0;
          assert(f.test(c) == direct(c, e, p));
        }
      }
    }
  }
}
int main() {
  audit();
  local(0, 2, 256);
  local(1, 5, 625);
  bool ok = verify(6, 66);
  ok = verify(32, 32) && ok;
  return ok ? 0 : 1;
}
