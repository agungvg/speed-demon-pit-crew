#!/usr/bin/env perl
# Traverse FAST: binary-heap Dijkstra, lazy deletion, early exit the
# moment the destination is popped. Adjacency as flat [to,w,to,w...]
# arrays to dodge per-edge arrayref derefs in the hot loop.
use strict; use warnings;
my ($edges_f, $q_f) = @ARGV;
open my $ef, '<', $edges_f or die $!;
my ($n) = split / /, scalar <$ef>; my @adj;
while (<$ef>) { my ($u, $v, $w) = split / /;
  push @{$adj[$u]}, $v, $w; push @{$adj[$v]}, $u, $w }
open my $qf, '<', $q_f or die $!;
while (<$qf>) { my ($src, $dst) = split / /; chomp $dst;
  my @dist = (1e18) x $n; $dist[$src] = 0;
  my @heap = ([0, $src]);   # [dist, node]
  while (@heap) {
    # pop min
    my $top = $heap[0]; my $last = pop @heap;
    if (@heap) { $heap[0] = $last; my $i = 0;
      while (1) { my ($l, $r, $m) = (2*$i+1, 2*$i+2, $i);
        $m = $l if $l < @heap && $heap[$l][0] < $heap[$m][0];
        $m = $r if $r < @heap && $heap[$r][0] < $heap[$m][0];
        last if $m == $i; @heap[$i,$m] = @heap[$m,$i]; $i = $m } }
    my ($d, $u) = @$top;
    next if $d > $dist[$u];
    last if $u == $dst;
    my $nbrs = $adj[$u] or next;
    for (my $i = 0; $i < @$nbrs; $i += 2) {
      my $nd = $d + $nbrs->[$i+1]; my $v = $nbrs->[$i];
      next unless $nd < $dist[$v];
      $dist[$v] = $nd;
      push @heap, [$nd, $v]; my $j = $#heap;
      while ($j > 0) { my $p = int(($j-1)/2);
        last if $heap[$p][0] <= $heap[$j][0];
        @heap[$p,$j] = @heap[$j,$p]; $j = $p }
    }
  }
  print(($dist[$dst] >= 1e18 ? -1 : $dist[$dst]), "\n");
}
