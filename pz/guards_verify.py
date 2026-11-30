"""Two gates (FREEDOM / LIONS), two guards: one always tells the truth, one always lies; you don't know which.
ONE yes/no-free question to ONE guard. Check every world: which gate is safe x which guard lies x which guard is asked."""
import itertools
def answer(liar, asked, safe, q):
    true_ans = q(liar, asked, safe)            # the gate number that is the honest answer
    return true_ans if asked != liar else 3 - true_ans
def other_would_say(liar, asked, safe):
    other = 1 - asked
    return safe if other != liar else 3 - safe # what the other guard would point to as FREEDOM
def which_is_free(liar, asked, safe): return safe
worlds = list(itertools.product((0, 1), (0, 1), (1, 2)))
def works(q, pick):
    return all(pick(answer(l, a, s, q)) == s for l, a, s in worlds)
assert not works(which_is_free, lambda g: g) and not works(which_is_free, lambda g: 3-g)
assert works(other_would_say, lambda g: 3-g)
assert all(answer(l, a, s, other_would_say) != s for l, a, s in worlds)
print('ANSWER: ask either guard "Which gate would the OTHER guard say is FREEDOM?" - he always points at LIONS, so take the other gate.')
