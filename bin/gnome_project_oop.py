from Bio.Seq import Seq
from Bio import SeqIO 
import matplotlib.pyplot as plt
from Bio import Align


def gc_count(seq):
    return  (seq.count("G") + seq.count("C")) / len(seq) * 100
    
    
class Sequence:
    def __init__(self, seq):
        self.seq = Seq(seq)
        
        
    def score(self):    

        for record in SeqIO.parse("data/reads.fastq","fastq"):
            print("=========Phred_quality=========:")
            print(record.letter_annotations["phred_quality"][::3])        
        
    def reverse_complement(self):
        print("Reverse_Complement:", self.seq.reverse_complement())
        
    def translation(self):
        print("Translation parent:", self.seq.translate())
        print("GC_Count:", gc_count("AAACCTTTTTTTTTTGGCGGCGTCGCGCCTTTG"))
        
    def k_mer(self, k):
        for i in range(len(self.seq) - k + 1 ):
            print("K_mer:",  self.seq[i:i+k] )
          
    def motif(self,k ):
        for i in  range(len(self.seq)): 
            if "TAA" == self.seq[i:i+k]:
                print("Its stop codon at", i)
                break
    def stat(self):
        print("Length", len(self.seq))
        print("Count A", self.seq.count("A"))
        print("Count C ", self.seq.count("C"))
        print("Count G", self.seq.count("G"))
        print("Count T", self.seq.count("T"))        
        a = self.seq.count("A")
        c = self.seq.count("C")
        g = self.seq.count("G")
        t = self.seq.count("T")
        data = [a,c,g,t]
        plt.hist(data, bins=4)
        plt.show()
                
    def alignment(self):

        aligner = Align.PairwiseAligner()
        alignments = aligner.align(ref.seq, ref1.seq)
        print(alignments[0])
        print("Score:", alignments[0].score)


ref = Sequence("AAACCCGGGTAAGGG")
ref1 = Sequence("CCGGTTAA")
ref.reverse_complement()
ref.translation()
ref.k_mer(5)
ref.motif(3)
#ref.score()
#ref.stat()

#ref1.stat()
ref.alignment()
ref1.alignment()


