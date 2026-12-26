#!/usr/bin/env perl
# Index NAIVE: documents parsed once, but no inverted index -- every
# query rescans every document. O(queries x docs). The snail.
use strict; use warnings;
my ($docs_f, $q_f) = @ARGV;
open my $df, '<', $docs_f or die $!; my @docs;
while (<$df>) { chomp; my ($id, $text) = split /\t/, $_, 2;
  my @w = split / /, $text;
  push @docs, [$id, \@w, { map { $_ => 1 } @w }] }
open my $qf, '<', $q_f or die $!; my $qi = 0;
while (<$qf>) { chomp; my ($kind, $a, $b) = split / /;
  my ($count, $sum) = (0, 0);
  for my $doc (@docs) {
    my $seen = $doc->[2];
    my $hit = $kind eq 'AND' ? ($seen->{$a} && $seen->{$b})
            : $kind eq 'OR'  ? ($seen->{$a} || $seen->{$b})
            : do { my $h = 0; my @w = @{$doc->[1]};
                   for my $i (0..$#w-1) { if ($w[$i] eq $a && $w[$i+1] eq $b) { $h = 1; last } } $h };
    if ($hit) { $count++; $sum += $doc->[0] }
  }
  print "$qi $count $sum\n"; $qi++;
}
