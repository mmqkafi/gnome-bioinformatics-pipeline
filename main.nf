#!/usr/bin/env nextflow
nextflow.enable.dsl=2

include { gnome  } from './modules/gnome_project_oop.nf'

workflow{

	ch = Channel.fromPath(params.reads)
	gnome(ch, file("bin/gnome_project_oop.py"))


}

