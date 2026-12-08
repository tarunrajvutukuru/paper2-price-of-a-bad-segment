package paper2;

import ca.uhn.hl7v2.DefaultHapiContext;
import ca.uhn.hl7v2.HapiContext;
import ca.uhn.hl7v2.parser.CanonicalModelClassFactory;
import ca.uhn.hl7v2.parser.PipeParser;
import ca.uhn.hl7v2.validation.impl.ValidationContextFactory;

import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.Stream;

/** Acceptance item 5: strict HAPI parse of every generated message. Mirrors the converter's parser choice
 *  (CanonicalModelClassFactory "2.6") but with HAPI's default validation ON (the converter parses leniently).
 *  Usage: java -cp v2fhir.jar paper2.Validate IN_DIR OUT_ERRORS.txt  -> prints "parsed N ok, M failed". */
public class Validate {
    public static void main(String[] args) throws Exception {
        Path in = Paths.get(args[0]); Path errOut = Paths.get(args[1]);
        HapiContext ctx = new DefaultHapiContext();
        ctx.setModelClassFactory(new CanonicalModelClassFactory("2.6"));
        ctx.setValidationContext(ValidationContextFactory.defaultValidation());
        PipeParser parser = ctx.getPipeParser();
        List<Path> files;
        try (Stream<Path> st = Files.walk(in)) {
            files = st.filter(p -> p.toString().endsWith(".hl7")).sorted().collect(Collectors.toList());
        }
        long ok = 0, fail = 0;
        try (PrintWriter w = new PrintWriter(Files.newBufferedWriter(errOut))) {
            for (Path f : files) {
                String msg = new String(Files.readAllBytes(f), StandardCharsets.UTF_8);
                try { parser.parse(msg); ok++; }
                catch (Exception e) { fail++; if (fail <= 200) w.println(in.relativize(f) + "\t" + e.getClass().getSimpleName() + ": " + String.valueOf(e.getMessage()).replace('\n', ' ')); }
            }
            w.println("# parsed " + ok + " ok, " + fail + " failed, validation=default, model=2.6 canonical");
        }
        System.out.println("parsed " + ok + " ok, " + fail + " failed (strict: HAPI default validation, 2.6 canonical model); errors -> " + errOut);
        ctx.close();
    }
}
