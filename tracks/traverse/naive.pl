#!/usr/bin/env perl
# Traverse NAIVE: textbook Dijkstra with an O(V) scan for the next node
# every step -- O(V^2) per query. The snail.
use strict; use warnings;
my ($edges_f, $q_f) = @ARGV;
open my $ef, '<', $edges_f or die $!;
my ($n) = split / /, scalar <$ef>; my @adj;
while (<$ef>) { my ($u, $v, $w) = split / /;
  push @{$adj[$u]}, [$v, $w]; push @{$adj[$v]}, [$u, $w] }
open my $qf, '<', $q_f or die $!;
while (<$qf>) { my ($src, $dst) = split / /; chomp $dst;
  my @dist = (1e18) x $n; my @done; $dist[$src] = 0;
  for (1..$n) {
    my ($u, $best) = (-1, 1e18);
    for my $i (0..$n-1) { if (!$done[$i] && $dist[$i] < $best) { $best = $dist[$i]; $u = $i } }
    last if $u < 0 || $u == $dst;
    $done[$u] = 1;
    for my $e (@{$adj[$u] // []}) {
      my $nd = $best + $e->[1];
      $dist[$e->[0]] = $nd if $nd < $dist[$e->[0]];
    }
  }
  print(($dist[$dst] >= 1e18 ? -1 : $dist[$dst]), "\n");
}
