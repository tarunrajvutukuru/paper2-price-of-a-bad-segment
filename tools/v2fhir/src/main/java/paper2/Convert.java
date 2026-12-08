package paper2;

import io.github.linuxforhealth.hl7.ConverterOptions;
import io.github.linuxforhealth.hl7.HL7ToFHIRConverter;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.Stream;

/**
 * Paper 2 stage 4 wrapper. Converts every *.hl7 under IN_DIR to a FHIR R4 collection bundle under OUT_DIR
 * using LinuxForHealth hl7v2-fhir-converter 1.0.19 with an explicit zone id (KT2: the converter otherwise
 * applies a silent default to timezone-less timestamps). One output file per input file, same stem, .json.
 * Usage: java -jar v2fhir.jar IN_DIR OUT_DIR [ZONE_ID]   (default zone America/New_York)
 * The wrapper adds no mapping logic of its own; it only calls the library and writes files.
 */
public class Convert {
  public static void main(String[] args) throws IOException {
    if (args.length < 2) { System.err.println("usage: IN_DIR OUT_DIR [ZONE_ID]"); System.exit(2); }
    Path in = Paths.get(args[0]), out = Paths.get(args[1]);
    String zone = args.length > 2 ? args[2] : "America/New_York";
    Files.createDirectories(out);
    ConverterOptions options = new ConverterOptions.Builder()
        .withZoneIdText(zone)
        .withPrettyPrint()
        .build();
    HL7ToFHIRConverter converter = new HL7ToFHIRConverter();
    List<Path> files;
    try (Stream<Path> s = Files.walk(in)) {
      files = s.filter(p -> p.toString().endsWith(".hl7")).sorted().collect(Collectors.toList());
    }
    int ok = 0, fail = 0;
    for (Path f : files) {
      Path rel = in.relativize(f);
      String stem = rel.toString().replaceFirst("\\.hl7$", "");
      Path target = out.resolve(stem + ".json");
      Files.createDirectories(target.getParent());
      try {
        String msg = new String(Files.readAllBytes(f), StandardCharsets.UTF_8).replace("\n", "\r");
        String json = converter.convert(msg, options);
        Files.write(target, json.getBytes(StandardCharsets.UTF_8));
        ok++;
      } catch (Exception e) {
        fail++;
        Files.write(out.resolve(stem + ".error.txt"), (e.getClass().getName() + ": " + e.getMessage()).getBytes(StandardCharsets.UTF_8));
        System.err.println("FAILED " + f + " : " + e.getMessage());
      }
    }
    System.out.println("converted " + ok + " ok, " + fail + " failed, zone " + zone + ", out " + out);
  }
}
