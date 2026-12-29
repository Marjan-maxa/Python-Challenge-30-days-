import math
import time
import tkinter as tk
from types import SimpleNamespace as NS

# ---- settings you can change -------------------------------------------
BODY_SEGMENTS = 14
TAIL_SEGMENTS = 16
BONE = "#ebf0ff"  # spine, legs, claws
RIB = "#8d9099"  # ribs
BACKGROUND = "#000000"
FIXED_SCALE = None  # e.g. 1.0 to fix the size, None = fit the window
# -------------------------------------------------------------------------

TAU = math.tau
PI = math.pi


def clamp(v, a, b):
    return min(b, max(a, v))


def lerp(a, b, t):
    return a + (b - a) * t


def ang_diff(a, b):
    d = (a - b) % TAU
    if d > PI:
        d -= TAU
    return d


def lerp_angle(a, b, t):
    return a + ang_diff(b, a) * t


def ease(t):
    return 2 * t * t if t < 0.5 else 1 - ((-2 * t + 2) ** 2) / 2


def smooth(f, k):
    """Frame-rate independent smoothing factor."""
    return 1 - (1 - f) ** k


def ik(ax, ay, fx, fy, l1, l2, bend):
    """Two-bone inverse kinematics. Returns the joint (knee or elbow)."""
    dx, dy = fx - ax, fy - ay
    d = clamp(math.hypot(dx, dy), 0.001, l1 + l2 - 0.01)
    base = math.atan2(dy, dx)
    cos_a = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)
    a = math.acos(cos_a) * bend
    return (ax + math.cos(base + a) * l1, ay + math.sin(base + a) * l1)


def quad(p0, c, p1, n=3):
    """Points along a quadratic curve, as a flat list for tkinter."""
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        pts += [
            u * u * p0[0] + 2 * u * t * c[0] + t * t * p1[0],
            u * u * p0[1] + 2 * u * t * c[1] + t * t * p1[1],
        ]
    return pts


class Scorpion:
    def __init__(self, canvas):
        self.cv = canvas
        self.active = False
        self.target = (0, 0)
        self.t = 0.0
        self.last = time.perf_counter()
        self.vel = [0.0, 0.0]
        self.turn = 0.0
        self.prev_h = 0.0
        self.tail_end = 0.0

        w, h = self._size()
        self.S = self._scale(w, h)
        length = 12 * self.S
        cx, cy = w / 2, h / 2
        self.spine = [[cx - i * length, cy] for i in range(BODY_SEGMENTS)]
        self.tail = [
            [cx - (BODY_SEGMENTS + i) * length, cy] for i in range(TAIL_SEGMENTS)
        ]
        self.tail_bend = [0.2] * TAIL_SEGMENTS
        self.tail_base = PI
        self.ang = [0.0] * BODY_SEGMENTS

        self.leg_anchors = [2, 4, 6, 8]
        self.leg_forward = [16, 5, -8, -22]
        self.legs = []
        for pair in range(4):
            for side in (-1, 1):
                self.legs.append(
                    NS(
                        pair=pair,
                        side=side,
                        group=(pair + (1 if side > 0 else 0)) % 2,
                        foot=None,
                        frm=None,
                        to=None,
                        t=1.0,
                        stepping=False,
                        ax=0,
                        ay=0,
                        knee=None,
                    )
                )
        self.arms = [
            NS(side=s, hand=None, open=0.3, ax=0, ay=0, elbow=None, dir=0)
            for s in (-1, 1)
        ]

        canvas.bind("<Motion>", self.on_move)
        canvas.bind("<B1-Motion>", self.on_move)
        canvas.bind("<Button-1>", self.on_move)

    # ------------------------------------------------------------------
    def _size(self):
        return max(self.cv.winfo_width(), 100), max(self.cv.winfo_height(), 100)

    @staticmethod
    def _scale(w, h):
        if FIXED_SCALE is not None:
            return FIXED_SCALE
        return clamp(min(w, h) / 760, 0.55, 1.1)

    def on_move(self, e):
        self.target = (e.x, e.y)
        self.active = True

    def body_width(self, u):
        return self.S * (5 + 14 * math.sin(PI * (0.12 + 0.8 * u)))

    # ------------------------------------------------------------------
    def update(self, k):
        W, H = self._size()
        S = self.S = self._scale(W, H)
        t = self.t
        spine = self.spine
        B = len(spine)
        head = spine[0]

        # where is the head going?
        if self.active:
            tx, ty = self.target
        else:
            tx = W / 2 + math.cos(t * 0.55) * W * 0.3
            ty = H / 2 + math.sin(t * 0.83) * H * 0.26

        dx, dy = tx - head[0], ty - head[1]
        dist = math.hypot(dx, dy) or 1
        stop_dist, max_sp = 46 * S, 10 * S
        sp = min(max_sp, (dist - stop_dist) * 0.07 + 0.6 * S) if dist > stop_dist else 0
        f = smooth(0.12, k)
        self.vel[0] = lerp(self.vel[0], dx / dist * sp, f)
        self.vel[1] = lerp(self.vel[1], dy / dist * sp, f)
        head[0] += self.vel[0] * k
        head[1] += self.vel[1] * k
        speed_n = clamp(math.hypot(*self.vel) / max_sp, 0, 1)

        # spine: each link follows the one ahead, with a limited bend
        length, max_bend, prev_ang = 12 * S, 0.38, None
        for i in range(1, B):
            p, q = spine[i], spine[i - 1]
            a = math.atan2(p[1] - q[1], p[0] - q[0])
            if prev_ang is not None:
                a = prev_ang + clamp(ang_diff(a, prev_ang), -max_bend, max_bend)
            p[0] = q[0] + math.cos(a) * length
            p[1] = q[1] + math.sin(a) * length
            prev_ang = a

        for i in range(1, B):
            self.ang[i] = math.atan2(
                spine[i - 1][1] - spine[i][1], spine[i - 1][0] - spine[i][0]
            )
        self.ang[0] = self.ang[1]

        heading = self.ang[0]
        self.turn = lerp(self.turn, ang_diff(heading, self.prev_h), smooth(0.2, k))
        self.prev_h = heading

        # tail: curls over the body, whips when turning
        last, before = spine[-1], spine[-2]
        rear = math.atan2(last[1] - before[1], last[0] - before[0])
        self.tail_base = lerp_angle(self.tail_base, rear, smooth(0.3, k))
        ta, px, py, tl = self.tail_base, last[0], last[1], 10 * S
        curl = 0.22 * (1 - 0.45 * speed_n)
        sway = 0.045 * (1.6 - speed_n)
        for j, pt in enumerate(self.tail):
            target = curl + math.sin(t * 1.8 - j * 0.4) * sway - self.turn * 1.2
            self.tail_bend[j] = lerp(
                self.tail_bend[j], target, smooth(0.22 - j * 0.01, k)
            )
            ta += self.tail_bend[j]
            px += math.cos(ta) * tl
            py += math.sin(ta) * tl
            pt[0], pt[1] = px, py
        self.tail_end = ta

        # legs: plant a foot, step when it gets too far away
        thr, l1, l2 = 20 * S, 24 * S, 30 * S
        any_step = [False, False]
        for leg in self.legs:
            if leg.stepping:
                any_step[leg.group] = True

        for leg in self.legs:
            idx = self.leg_anchors[leg.pair]
            fx, fy = math.cos(self.ang[idx]), math.sin(self.ang[idx])
            px_, py_ = -fy, fx
            c = spine[idx]
            bw = self.body_width(idx / (B - 1))
            leg.ax = c[0] + px_ * leg.side * bw * 0.55
            leg.ay = c[1] + py_ * leg.side * bw * 0.55

            fw = self.leg_forward[leg.pair] * S
            sd = 38 * S * leg.side
            rx = c[0] + px_ * sd + fx * fw
            ry = c[1] + py_ * sd + fy * fw
            if leg.foot is None:
                leg.foot = [rx, ry]

            d = math.hypot(leg.foot[0] - rx, leg.foot[1] - ry)
            if not leg.stepping:
                other = any_step[1 - leg.group]
                if (d > thr and not other) or d > thr * 2.4:
                    leg.frm = list(leg.foot)
                    leg.t = 0.0
                    leg.stepping = True
                    any_step[leg.group] = True
            if leg.stepping:
                leg.to = (rx + self.vel[0] * 6, ry + self.vel[1] * 6)
                leg.t += (0.13 + speed_n * 0.1) * k
                e = ease(min(1.0, leg.t))
                leg.foot[0] = lerp(leg.frm[0], leg.to[0], e)
                leg.foot[1] = lerp(leg.frm[1], leg.to[1], e)
                if leg.t >= 1:
                    leg.stepping = False
            leg.knee = ik(leg.ax, leg.ay, leg.foot[0], leg.foot[1], l1, l2, -leg.side)

        # claws
        a1 = a2 = 34 * S
        hf, hy = math.cos(self.ang[0]), math.sin(self.ang[0])
        hpx, hpy = -hy, hf
        for arm in self.arms:
            s = arm.side
            fwd = 50 * S + math.sin(t * 1.7 + s) * 5 * S
            out = 28 * S + math.cos(t * 2.1 + s) * 4 * S
            rhx = head[0] + hf * fwd + hpx * s * out
            rhy = head[1] + hy * fwd + hpy * s * out
            if arm.hand is None:
                arm.hand = [rhx, rhy]
            g = smooth(0.2, k)
            arm.hand[0] = lerp(arm.hand[0], rhx, g)
            arm.hand[1] = lerp(arm.hand[1], rhy, g)
            s1 = spine[1]
            arm.ax = s1[0] + hpx * s * 7 * S
            arm.ay = s1[1] + hpy * s * 7 * S
            arm.elbow = ik(arm.ax, arm.ay, arm.hand[0], arm.hand[1], a1, a2, s)
            arm.dir = math.atan2(arm.hand[1] - arm.elbow[1], arm.hand[0] - arm.elbow[0])
            idle = 0.25 + 0.2 * math.sin(t * 2.3 + s * 1.7)
            arm.open = lerp(arm.open, lerp(idle, 0.95, speed_n), smooth(0.15, k))

    # ------------------------------------------------------------------
    def draw(self):
        cv, S = self.cv, self.S
        cv.delete("all")
        lw = lambda v, lo: max(lo, v * S)

        # legs
        for leg in self.legs:
            if not leg.knee:
                continue
            cv.create_line(
                leg.ax,
                leg.ay,
                *leg.knee,
                *leg.foot,
                fill=BONE,
                width=lw(1.6, 1.2),
                capstyle="round",
                joinstyle="round"
            )
            fa = math.atan2(leg.foot[1] - leg.knee[1], leg.foot[0] - leg.knee[0])
            for j in (-1, 0, 1):
                cv.create_line(
                    leg.foot[0],
                    leg.foot[1],
                    leg.foot[0] + math.cos(fa + j * 0.7) * 6 * S,
                    leg.foot[1] + math.sin(fa + j * 0.7) * 6 * S,
                    fill=BONE,
                    width=lw(1.6, 1.2),
                    capstyle="round",
                )
            r = 2 * S
            cv.create_oval(
                leg.knee[0] - r,
                leg.knee[1] - r,
                leg.knee[0] + r,
                leg.knee[1] + r,
                fill=BONE,
                outline="",
            )

        # claws
        for arm in self.arms:
            if not arm.elbow:
                continue
            cv.create_line(
                arm.ax,
                arm.ay,
                *arm.elbow,
                *arm.hand,
                fill=BONE,
                width=lw(2.2, 1.6),
                capstyle="round",
                joinstyle="round"
            )
            for (x, y), rr in ((arm.elbow, 2.4 * S), (arm.hand, 2.6 * S)):
                cv.create_oval(x - rr, y - rr, x + rr, y + rr, fill=BONE, outline="")
            L = 26 * S
            ux, uy = math.cos(arm.dir), math.sin(arm.dir)
            gap = L * (0.1 + 0.36 * arm.open)
            hx, hy = arm.hand
            for kk in (-1, 1):
                vx, vy = -uy * kk, ux * kk
                pts = quad(
                    (hx, hy),
                    (
                        hx + ux * L * 0.45 + vx * (gap + L * 0.3),
                        hy + uy * L * 0.45 + vy * (gap + L * 0.3),
                    ),
                    (hx + ux * L + vx * gap, hy + uy * L + vy * gap),
                    6,
                )
                cv.create_line(*pts, fill=BONE, width=lw(2.2, 1.6), capstyle="round")

        # ribs along body and tail
        chain = self.spine + self.tail
        B, n = len(self.spine), len(chain)
        widths = [
            (
                self.body_width(i / (B - 1))
                if i < B
                else S * (8.5 - 7 * ((i - B) / (n - B - 1)))
            )
            for i in range(n)
        ]
        subs = 2
        for i in range(n - 1):
            c0, c1 = chain[i], chain[i + 1]
            fx, fy = c0[0] - c1[0], c0[1] - c1[1]
            fl = math.hypot(fx, fy) or 1
            fx, fy = fx / fl, fy / fl
            px, py = -fy, fx
            for sb in range(subs):
                u = sb / subs
                cx, cy = lerp(c0[0], c1[0], u), lerp(c0[1], c1[1], u)
                w = lerp(widths[i], widths[i + 1], u)
                for sd in (-1, 1):
                    pts = quad(
                        (cx, cy),
                        (
                            cx + px * sd * w * 0.65 + fx * w * 0.2,
                            cy + py * sd * w * 0.65 + fy * w * 0.2,
                        ),
                        (
                            cx + px * sd * w - fx * w * 0.6,
                            cy + py * sd * w - fy * w * 0.6,
                        ),
                        3,
                    )
                    cv.create_line(*pts, fill=RIB, width=1)

        # spine
        flat = [v for p in chain for v in p]
        cv.create_line(
            *flat, fill=BONE, width=lw(1.8, 1.4), capstyle="round", joinstyle="round"
        )

        # stinger
        tip, ta = chain[-1], self.tail_end
        tux, tuy = math.cos(ta), math.sin(ta)
        tvx, tvy = -tuy, tux
        r = 3.6 * S
        cv.create_oval(
            tip[0] - r, tip[1] - r, tip[0] + r, tip[1] + r, fill=BONE, outline=""
        )
        pts = quad(
            (tip[0], tip[1]),
            (tip[0] + tux * 16 * S, tip[1] + tuy * 16 * S),
            (
                tip[0] + tux * 12 * S + tvx * 11 * S,
                tip[1] + tuy * 12 * S + tvy * 11 * S,
            ),
            6,
        )
        cv.create_line(*pts, fill=BONE, width=lw(2, 1.6), capstyle="round")

        # head
        h, ha = self.spine[0], self.ang[0]
        hx, hy = math.cos(ha), math.sin(ha)
        hpx, hpy = -hy, hx
        ox, oy = h[0] + hx * 2 * S, h[1] + hy * 2 * S
        ring = []
        for i in range(18):
            a = i / 18 * TAU
            ex, ey = math.cos(a) * 8 * S, math.sin(a) * 6 * S
            ring += [ox + ex * hx - ey * hy, oy + ex * hy + ey * hx]
        cv.create_polygon(*ring, outline=BONE, fill="", width=lw(1.5, 1.2))
        for m in (-1, 1):
            ex = h[0] + hx * 5 * S + hpx * 3 * S * m
            ey = h[1] + hy * 5 * S + hpy * 3 * S * m
            cv.create_oval(
                ex - 1.4 * S,
                ey - 1.4 * S,
                ex + 1.4 * S,
                ey + 1.4 * S,
                fill=BONE,
                outline="",
            )
            cv.create_line(
                h[0] + hx * 9 * S + hpx * m * 2 * S,
                h[1] + hy * 9 * S + hpy * m * 2 * S,
                h[0] + hx * 15 * S + hpx * m * S,
                h[1] + hy * 15 * S + hpy * m * S,
                fill=BONE,
                width=lw(1.5, 1.2),
                capstyle="round",
            )


def main():
    root = tk.Tk()
    root.title("Scorpion cursor")
    root.geometry("1000x700")
    root.configure(bg=BACKGROUND)
    canvas = tk.Canvas(root, bg=BACKGROUND, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    root.bind("<Escape>", lambda e: root.destroy())
    root.update()

    scorpion = Scorpion(canvas)

    def frame():
        now = time.perf_counter()
        dt = min(0.05, now - scorpion.last)
        scorpion.last = now
        scorpion.t += dt
        scorpion.update(dt * 60)
        scorpion.draw()
        root.after(16, frame)

    frame()
    root.mainloop()


if __name__ == "__main__":
    main()
