from preloaded import codons
​
def translate_with_frame(dna, frames=[1,2,3,-1,-2,-3]):
    comp = {'A':'T', 'T':'A', 'G':'C', 'C':'G'}
    rc = ''.join(comp[c] for c in reversed(dna))
    result = []
    for f in frames:
        if f > 0:
            result.append(translate(dna[f-1:]))
        else:
            result.append(translate(rc[abs(f)-1:]))
    return result
​
def translate(seq):
    return ''.join(codons[seq[i:i+3]] for i in range(0, len(seq)-2, 3))