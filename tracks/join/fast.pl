#!/usr/bin/env perl
# Join FAST: regions in a hash (O(1) join). Records: accumulate physical
# lines until quote parity is even (handles embedded newlines), take a
# split() fast path when a row has no quotes at all, and only pay for a
# real CSV field parse on hostile rows. We only need fields 2 and 3, so
# the hostile note in field 4 is never unescaped.
use strict; use warnings;
my ($rec_f, $reg_f) = @ARGV;
open my $rf, '<', $reg_f or die $!; my %regions; <$rf>;
while (<$rf>) { chomp; s/\r$//; my ($id, $name) = split /,/, $_, 2; $regions{$id} = $name }
open my $fh, '<', $rec_f or die $!; <$fh>;  # header
my %agg; my $buf = '';
while (my $line = <$fh>) {
  $buf .= $line;
  my $quotes = () = $buf =~ /"/g;
  next if $quotes % 2;               # still inside a quoted field
  my $row = $buf; $buf = '';
  my (undef, $rid, $amount);
  if (index($row, '"') < 0) { (undef, $rid, $amount) = split /,/, $row }
  else { $row =~ /^[^,]*,(\d+),(\d+),/; ($rid, $amount) = ($1, $2) }
  my $e = $agg{$rid} ||= [0, 0]; $e->[0]++; $e->[1] += $amount;
}
for my $rid (sort { $a <=> $b } keys %agg) {
  print "$rid $regions{$rid} $agg{$rid}[0] $agg{$rid}[1]\n";
}
