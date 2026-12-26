#!/usr/bin/env perl
# Index FAST: inverted index. term -> {docid => "pos,pos,..."}.
# AND intersects from the smaller posting list; PHRASE checks positions.
use strict; use warnings;
my ($docs_f, $q_f) = @ARGV;
open my $df, '<', $docs_f or die $!; my %idx;
while (<$df>) { chomp; my ($id, $text) = split /\t/, $_, 2;
  my @w = split / /, $text;
  for my $i (0..$#w) { $idx{$w[$i]}{$id} .= "$i," } }
open my $qf, '<', $q_f or die $!; my $qi = 0;
while (<$qf>) { chomp; my ($kind, $a, $b) = split / /;
  my $pa = $idx{$a} // {}; my $pb = $idx{$b} // {};
  my ($count, $sum) = (0, 0);
  if ($kind eq 'OR') {
    my %u = (%$pa, %$pb); $count = keys %u; $sum += $_ for keys %u;
  } elsif ($kind eq 'AND') {
    my ($small, $big) = keys(%$pa) < keys(%$pb) ? ($pa, $pb) : ($pb, $pa);
    for my $id (keys %$small) { if (exists $big->{$id}) { $count++; $sum += $id } }
  } else {  # PHRASE: b must sit at pos+1 of an a
    for my $id (keys %$pa) {
      next unless exists $pb->{$id};
      my %bp = map { $_ => 1 } split /,/, $pb->{$id};
      for my $p (split /,/, $pa->{$id}) {
        if ($bp{$p+1}) { $count++; $sum += $id; last } }
    }
  }
  print "$qi $count $sum\n"; $qi++;
}
