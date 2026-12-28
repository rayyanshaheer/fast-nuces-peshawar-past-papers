# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** (e.g. CS14ABC)  
**Semester:** FALL - 2019  
**Time Allowed:** 1:00 hour  
**Course:** Introduction to Bioinformatics (CS460)  
**Examination:** Sessional - I  
**Total Marks:** 40  
**Weightage:** 15  
**Date:** 23-09-2019  
**Instructor:** Dr. Hafeez Ur Rehman  

---

**NOTE:** Read all questions carefully. All the questions carry equal marks.

---

## Question # 01:  
What is Central Dogma of molecular biology? Also, explain its processes by highlighting the roles of Polymerase, Ribosome, mRNA, rRNA, and tRNA. [Marks: 10]

---

## Question # 02:  
Suppose you want to model the behavior of the following Gene Regulatory Network using Boolean networks and answer the following: [Marks: 5 × 4]

1. Identify and write Boolean functions.  
2. Identify all possible biological constraints.  
3. Write initial probe state.  
4. Write 3 states (depicting system progression) from initial probe satisfying all constraints.  
5. Write Attractor State of the system.


![Gene Regulatory Network diagram with nodes G1, G2, G3, miRNA₁, mRNA₂, mRNA₃ and directed edges](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    G1 --> miRNA1
    G2 --> mRNA2
    G3 --> mRNA3
    G3 --> mRNA2
    miRNA1 -- inhibition --> mRNA2
```

- Nodes: G1, G2, G3 (genes), miRNA1 (microRNA), mRNA2, mRNA3 (mRNAs)
- Directed edges: G1 activates miRNA1; G2 and G3 activate mRNA2; G3 activates mRNA3; miRNA1 inhibits mRNA2 (indicated by perpendicular bar)
- The inhibition edge from miRNA1 to mRNA2 is a regulatory repression, not activation.

</details>


---

## Question # 03:  
Convert the following DNA sequence into all possible proteins and use the following codon table for mapping. Also, note that the underlined sequence segment is an intron. [Marks: 10]

**DNA Sequence:** TACÇAATCAGGAATTC AAAGAGTACT

### Codon Table

| First base | U | C | A | G |
|------------|---|---|---|---|
| **U**      | UUU - Phenylalanine F<br>UUC - Phenylalanine F<br>UUA - Leucine L<br>UUG - Leucine L | UCU - Serine S<br>UCC - Serine S<br>UCA - Serine S<br>UCG - Serine S | UAU - Tyrosine Y<br>UAC - Tyrosine Y<br>UAA - Stop codon<br>UAG - Stop codon | UGU - Cysteine C<br>UGC - Cysteine C<br>UGA - Stop codon<br>UGG - Tryptophan W |
| **C**      | CUU - Leucine L<br>CUC - Leucine L<br>CUA - Leucine L<br>CUG - Leucine L | CCU - Proline P<br>CCC - Proline P<br>CCA - Proline P<br>CCG - Proline P | CAU - Histidine H<br>CAC - Histidine H<br>CAA - Glutamine Q<br>CAG - Glutamine Q | CGU - Arginine R<br>CGC - Arginine R<br>CGA - Arginine R<br>CGG - Arginine R |
| **A**      | AUU - Isoleucine I<br>AUC - Isoleucine I<br>AUA - Isoleucine I<br>AUG - Methionine start codon | ACU - Threonine T<br>ACC - Threonine T<br>ACA - Threonine T<br>ACG - Threonine T | AAU - Asparagine N<br>AAC - Asparagine N<br>AAA - Lysine K<br>AAG - Lysine K | AGU - Serine S<br>AGC - Serine S<br>AGA - Arginine R<br>AGG - Arginine R |
| **G**      | GUU - Valine V<br>GUC - Valine V<br>GUA - Valine V<br>GUG - Valine V | GCU - Alanine A<br>GCC - Alanine A<br>GCA - Alanine A<br>GCg - Alanine A | GAU - Aspartic acid D<br>GAC - Aspartic acid D<br>GAA - Glutamic acid E<br>GAG - Glutamic acid E | GGU - Glycine G<br>GGC - Glycine G<br>GGA - Glycine G<br>GGG - Glycine G |
