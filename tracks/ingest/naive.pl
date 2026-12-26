#!/usr/bin/env perl
# Ingest NAIVE: split every line, regex-parse the timestamp, keep every
# latency, sort each group. The snail.
use strict; use warnings;
my ($file) = @ARGV; open my $fh, '<', $file or die $!;
my (%lat, %err);
while (my $line = <$fh>) {
  chomp $line;
  my @p = split / /, $line;
  my ($y,$mo,$d,$h) = $p[0] =~ /^(\d+)-(\d+)-(\d+)T(\d+):/;
  my $hour = sprintf "%04d-%02d-%02dT%02d", $y,$mo,$d,$h;
  my $key = "$hour $p[2]";
  push @{$lat{$key}}, $p[4];
  $err{$key}++ if $p[3] >= 500;
}
for my $key (sort keys %lat) {
  my @s = sort { $a <=> $b } @{$lat{$key}};
  my $n = @s;
  my $pct = sub { $s[int(($_[0]/100)*$n + 0.999999) - 1] };
  printf "%s %d %d %d %d %.4f\n", $key, $n, $pct->(50), $pct->(95), $pct->(99),
         ($err{$key}//0)/$n;
}
