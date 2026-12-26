#!/usr/bin/env perl
# Ingest FAST: hour is substr(), never parsed; split() once per line;
# latencies go into a frequency histogram so percentiles walk unique
# values instead of sorting n samples per group.
use strict; use warnings;
my ($file) = @ARGV; open my $fh, '<', $file or die $!;
my %g;   # "hour endpoint" -> [count, errors, {lat=>freq}]
while (my $line = <$fh>) {
  my (undef, undef, $ep, $st, $lat) = split / /, $line;
  my $e = $g{substr($line, 0, 13) . " $ep"} ||= [0, 0, {}];
  $e->[0]++; $e->[1]++ if $st >= 500; $e->[2]{$lat + 0}++;
}
for my $key (sort keys %g) {
  my ($n, $err, $hist) = @{$g{$key}};
  my @vals = sort { $a <=> $b } keys %$hist;
  my %want = map { $_ => int(($_/100)*$n + 0.999999) } (50, 95, 99);
  my (%got, $cum);
  for my $v (@vals) { $cum += $hist->{$v};
    for my $p (50, 95, 99) { $got{$p} //= $v if $cum >= $want{$p} } }
  printf "%s %d %d %d %d %.4f\n", $key, $n, @got{50,95,99}, $err/$n;
}
